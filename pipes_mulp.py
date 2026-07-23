import multiprocessing

def sender_process(conn):
    conn.send("Message from the child process")
    conn.close()

if __name__ == "__main__":
    # parent_conn and child_conn are the two ends of the pipe
    parent_conn, child_conn = multiprocessing.Pipe()

    p = multiprocessing.Process(target=sender_process, args=(child_conn,))
    p.start()

    # Receive message from the other end
    print(f"Main received: {parent_conn.recv()}")
    p.join()
