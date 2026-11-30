import time

time01 = time.time()     #起始时刻

a=""
for i in rang(10000000):
    a+="sxt"
time02 = time.time()     #终止时间
print("运行时间："+str(time02-time01))
