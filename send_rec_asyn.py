
import asyncio

async def tcp_echo_client(message):
    # Establish a connection to the server
    reader, writer = await asyncio.open_connection('127.0.0.1', 8888)

    # Sending data
    print(f'Send: {message!r}')
    writer.write(message.encode())
    await writer.drain()  # Wait until the buffer is cleared

    # Receiving data
    data = await reader.read(100)
    print(f'Received: {data.decode()!r}')

    # Closing the connection
    print('Close the connection')
    writer.close()
    await writer.wait_closed()

if __name__ == "__main__":
    asyncio.run(tcp_echo_client('Hello World!'))
