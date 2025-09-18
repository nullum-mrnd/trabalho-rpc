import rpyc
import sys
import time


if len(sys.argv) < 2:
    exit("Usage {} SERVER".format(sys.argv[0]))

server = sys.argv[1]
conn = rpyc.connect(server,18861)

n = input('Insira um número: ')
array = [x for x in range(0, int(n))]

start = time.time()

print(conn.root.soma_array(array))

end = time.time()
print(end-start)

