"""
Test the environment to make sure everything is installed correctly.
"""
import torch
import requests
import sys
from rich import print
import redis
import fastapi

#def check_redis():
#    try:
#        r = redis.Redis(host='localhost', port=6379, decode_responses=True,db=0)
#        if r.ping():
#            print("[bold green]Redis is connected.[/bold green]")
#            r.set('test_key','Redis is working with UV')
#            print(f"[bold green] check: {r.get('test_key')}[/bold green]")
#            r.delete('test_key')
#    
#    except redis.exceptions.ConnectionError as e:
#        print(f"[bold red]Could not connect to Redis: {e}[/bold red]")

def check_fastapi():
    try:
        app = fastapi.FastAPI()
        print("[bold green]FastAPI is installed.[/bold green]")
    except ImportError as e:
        print(f"[bold red]FastAPI is not installed: {e}[/bold red]")


def check_env():
    print("[bold green]###### Environment Check ######[/bold green]")
    
    try:
        print(f"[bold]---> Requests version:[/bold] {requests.__version__}")
    except ImportError:
        print("[bold red]requests not installed.[/bold red]")

    print(f"[bold]--->Torch version:[/bold] {torch.__version__}")
    
    cuda_available = torch.cuda.is_available()
    print(f"[bold]CUDA available:[/bold] {cuda_available}")
    
    if cuda_available:
        print(f"[bold]Torch built with CUDA:[/bold] {torch.version.cuda}")
             
        try:
            x = torch.tensor([1.0]).cuda()
            print("[bold green]GPU tensor test passed.[/bold green]")
        except Exception as e:
            print(f"[bold red]GPU tensor test failed: {e}[/bold red]")
    else:
        print("[bold red]CUDA is not available. Check NVIDIA drivers/torch install.[/bold red]")

if __name__ == "__main__":
    check_env()
#    check_redis()
    check_fastapi()
