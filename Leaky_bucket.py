
cap = int(input("Enter the bucket size: "))
process = int(input("Enter the processing rate: "))
nsec = int(input("Enter the number of seconds: "))

inp = []

for i in range(nsec):
    x = int(input(f"Enter packet size at {i+1} sec: "))
    inp.append(x)

count = 0
drop = 0

print("\nSecond\tReceived\tSent\tLeft\tDropped")
print("---------------------------------------------")

i = 0

while i < nsec or count > 0:

    if i < nsec:
        count += inp[i]
        received = inp[i]
    else:
        received = 0

    if count > cap:
        drop = count - cap
        count = cap

    sent = min(count, process)
    count -= sent

    print(i+1, "\t", received, "\t\t", sent,
          "\t", count, "\t", drop)

    drop = 0
    i += 1
