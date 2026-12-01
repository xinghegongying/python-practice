#电池组5天的温度记录
temps = [28.5, 31.2, 35.6, 33.1, 29.3]
#1.把每天的温度记下来
for i in range (len(temps)):
    print("第", i + 1, "天：", temps[i], "度")
# 2.算出平均温度
total = 0
for t in temps:
    total = total + t
avg = total / len(temps)
print("平均温度：",round(avg,2))
# 3.找出最高温度
hottest = temps[0]
for t in temps:
    if t > hottest:
        hottest = t
print("最高温度:",hottest)
