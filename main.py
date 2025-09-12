# 在这个文件下编写代码，题目具体要求见README.md文件
#weightConvert.py
weightStr=input()
if weightStr[-2]in['kg']:
  pd=eval(weightStr[0:-2])*2.2046
  print("转换后的英制重量是{:.3f}pd".format(pd))
elif weightStr[-2]in['pd']:
  kg=aval(weightStr[0:-2])/2.2046
  print("转换后的公制重量是{:.3f}kg".format(kg))
else:
  print("输入格式错误")
