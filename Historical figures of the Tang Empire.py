
import tkinter as tk

def check_person(): 

gg="李世民"    #年龄
j8="你好，请你输入你的名字"  #欢迎语
print(j8)


gg=input("请输入你的名字：")


if gg=="李世民":
    print("大唐需要你的闪电归来，" + gg + "陛下")
elif gg=="李白":
    print("你好你走错了，" + gg  +"诗仙"+ "先生")
elif gg=="杜甫":
    print("你好你走错了，" + gg  + "诗圣" + "先生")
elif gg=="武媚娘":
    print(gg + "别篡位当皇帝，")
else:
    print("抱歉这位吴彦祖，我不认识你。")



