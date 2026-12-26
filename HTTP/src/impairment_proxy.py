"""User-space impairment fallback if kernel netem is unavailable.
QUIC: real random UDP datagram drops. TCP: loss-like retransmission stalls,
not true packet loss. Both use same port. For fair real packet loss use netem.
"""
import asyncio, random
rng=random.Random(407)
stats={'udp_seen':0,'udp_dropped':0,'tcp_chunks':0,'tcp_stalled':0}
LISTEN=8444; TARGET=8443
async def relay(reader,writer):
    try:
        while data:=await reader.read(8192):
            stats['tcp_chunks']+=1
            if rng.random()<.03:
                stats['tcp_stalled']+=1;await asyncio.sleep(.2)
            writer.write(data);await writer.drain()
    except (ConnectionError,asyncio.CancelledError):pass
    finally:writer.close()
async def tcp(client_r,client_w):
    remote_r,remote_w=await asyncio.open_connection('127.0.0.1',TARGET)
    await asyncio.gather(relay(client_r,remote_w),relay(remote_r,client_w),return_exceptions=True)
def drop():
    stats['udp_seen']+=1
    if rng.random()<.03:stats['udp_dropped']+=1;return True
    return False
class Remote(asyncio.DatagramProtocol):
    def __init__(self,front,addr):self.front=front;self.addr=addr
    def datagram_received(self,data,addr):
        if not drop():self.front.sendto(data,self.addr)
class Front(asyncio.DatagramProtocol):
    def connection_made(self,transport):self.transport=transport;self.peers={}
    def datagram_received(self,data,addr):
        if not drop():asyncio.create_task(self.send(data,addr))
    async def send(self,data,addr):
        if addr not in self.peers:
            # Reserve a future to prevent duplicate connections for the same client.
            self.peers[addr]=asyncio.ensure_future(asyncio.get_running_loop().create_datagram_endpoint(lambda:Remote(self.transport,addr),remote_addr=('127.0.0.1',TARGET)))
        transport,_=await self.peers[addr];transport.sendto(data)
async def main():
    loop=asyncio.get_running_loop()
    await loop.create_datagram_endpoint(Front,local_addr=('127.0.0.1',LISTEN))
    server=await asyncio.start_server(tcp,'127.0.0.1',LISTEN)
    while True:
        await asyncio.sleep(.5);print(stats,flush=True)
if __name__=='__main__':asyncio.run(main())
