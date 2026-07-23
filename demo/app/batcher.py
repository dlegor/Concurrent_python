import asyncio
import logging
import os
from concurrent.futures import ThreadPoolExecutor
from typing import List, Tuple

from .model import InferenceModel

logger = logging.getLogger(__name__)

#config; I just chose reasonable values ​​to test the code.
MAX_BATCH_SIZE: int = int(os.getenv("MAX_BATCH_SIZE", "128"))
MAX_WAIT_MS: float = float(os.getenv("MAX_WAIT_MS", "5"))
BATCHER_WORKERS: int = int(os.getenv("BATCHER_WORKERS", "4"))


class DynamicBatcher:
    """
    Groups inference requests
    """

    def __init__(self,model: InferenceModel,max_batch_size: int = MAX_BATCH_SIZE,
                 max_wait_ms: float = MAX_WAIT_MS,n_workers: int = BATCHER_WORKERS) -> None:
       
        self._model = model
        self._max_batch = max_batch_size
        self._max_wait_s = max_wait_ms / 1000.0

        self._queue=asyncio.Queue()

        # Thread pool; only one batch runs at a time.
        self._executor = ThreadPoolExecutor(max_workers=n_workers, 
                                            thread_name_prefix="dyn-batcher")
        self._task = None

        # metrics
        self.total_batches: int = 0
        self.total_items_processed: int = 0
        self.max_observed_batch_size: int = 0

    async def _inference_manager(self) -> None:
        """
        The Inference Manager does the following:
          * Blocks until at least one item arrives.
          * Collects as many additional items as possible within the `max_wait_s` timeframe.
          * Executes an inference step (forward pass) for all collected items.
        """
        loop = asyncio.get_running_loop()

        while True:
            # wait for the first item
            try:
                first = await asyncio.wait_for(self._queue.get(), 
                                               timeout=self._max_wait_s)
            except asyncio.TimeoutError:
                continue  # queue was empty; go back and wait

            items = [first]

            # Use the captured elements within the time window.
            deadline = loop.time() + self._max_wait_s
            while len(items) < self._max_batch:
                remaining = deadline - loop.time()
                if remaining <= 0:
                    break
                try:
                    item = await asyncio.wait_for(self._queue.get(), 
                                                  timeout=remaining)
                    items.append(item)

                except asyncio.TimeoutError:
                    break

            features_batch = [f for f, _ in items]
            futures = [fut for _, fut in items]
            n = len(items)

            # metrics
            self.total_batches += 1
            self.total_items_processed += n
            if n > self.max_observed_batch_size:
                self.max_observed_batch_size = n

            # Run inference in the thread pool 
            try:
                scores = await loop.run_in_executor( self._executor,
                                                    self._model.run_batch,
                                                    features_batch)
                
                # Futures & Scores 
                for fut, score in zip(futures, scores):
                    if not fut.done():
                        fut.set_result(score)

            except Exception as e:

                logger.error(f"DynamicBatcher inference error:{e}")
                
                for fut in futures:
                    if not fut.done():
                        fut.set_exception(e)

    async def infer(self, features: List[float]) -> float:
        """
        Submit one feature vector for inference and await its score.

        """
        loop = asyncio.get_running_loop()
        future = loop.create_future()

        await self._queue.put((features, future))
        
        return await future


    def start(self) -> None:
        """Launches the `inference_manager` when the API lifespan starts"""

        self._task = asyncio.create_task(self._inference_manager(), name="dynamic-batcher")
        
        tmp=self._max_wait_s * 1000

        logger.info(f"DynamicBatcher started max_batch={self._max_batch}, \
                    max_wait={tmp:.1f} ms, workers={self._executor._max_workers}")


    async def stop(self) -> None:
        """Stop the inference_manager and shutdown the executor"""
        
        if self._task and not self._task.done():
            self._task.cancel()
            try:
                await self._task
            except asyncio.CancelledError:
                pass
        self._executor.shutdown(wait=False)
        logger.info("DynamicBatcher stopped.")

    def get_stats(self) -> dict:
        """ Metrics"""
        return {
            "max_batch_size_cfg": self._max_batch,
            "max_wait_ms_cfg": self._max_wait_s * 1000,
            "total_batches_processed": self.total_batches,
            "total_items_processed": self.total_items_processed,
            "avg_batch_size": (
                round(self.total_items_processed / self.total_batches, 1)
                if self.total_batches > 0
                else 0.0
            ),
            "max_observed_batch_size": self.max_observed_batch_size,
        }

