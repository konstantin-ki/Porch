import math
from dotenv import load_dotenv
import os

load_dotenv()

'''
def angleH(len,wid,dia,shi):
	A=wid-2*shi                            #Ширина крыльца без бруса
	k=int(A/dia)                           #Коэффициент пропорциональности
	a=1/k**2-1
	b=-2*len/k     
	A=wid-2*shi                            #Ширина крыльца без бруса
	k=int(A/dia)                           #Коэффициент пропорциональности
	a=1/k**2-1                             #Старший коэффициент квадратного уравнения
	b=-2*len/k                             #Младший коэффициент квадратного уравнения
	c=len**2+A**2                          #Младший коэффициент квадратного уравнения
	D=b**2-4*a*c                           #Дискриминант
	C1=(-math.sqrt(D)-b)/(2*a)             #Первый корень
	C2=(math.sqrt(D)-b)/(2*a)              #Второй корень
	C=int(max(C1,C2))                      #Нахождение большего корня
	B=int(math.sqrt(C**2-A**2))            #Нахождение большей ширины по теореме Пифагора
	c=int(C/k)                             #Меньшая диагональ
	b=int(B/k)                             #Меньшая ширина
	alpha=int(math.acos(A/C)/(math.pi/180))#Расчёт угла
	print(f"Большая диагональ: {C} мм")    #Вывод информации
	print(f"Большая ширина: {B} мм")
	print(f"Меньшая дагональ: {c} мм")
	print(f"Меньшая ширина: {b} мм")
	print("     ")
	print(f"Угол спила горизонтальной диагональной доски в градусах: {alpha}")
'''
def angleV(lend,wid,dia,shi,V):
	A=wid-2*shi#Ширина крыльца без бруса
	B=V-shi
	radDeg=math.pi/180
	alpha=round(math.atan(B/A)/radDeg,2)
	print("     ")
	print(f"Угол спила вертикальной диагональной доски в градусах: {alpha}")	
def lens(lend,wid2):
	c=lend/wid2
	c=math.ceil(c)
	print(f"Количество досок на верхнем уровне: {c}")
	lend=c*wid2
	print(f"Ширина верхнего уровня(округлённая):{lend}")

def count():
	cond=input("Включить ручной ввод переменных(напишите 1): ")
	if cond=="1":
		print("Все числа писать в милиметрах")
		lend=int(input("длина крыльца(от дома): "))
		wid=int(input("ширина крыльца: "))
		wid2=int(input("ширина верхней доски(для ступенек): "))
		dia=int(input("ширина диагональной доски:  "))
		shi=int(input("ширина основного бруса: "))
		V=int(input("высота крыльца: "))
	else:
		lend=1500     #Длина крыльца от дома
		wid=1500      #Ширина прохода
		wid2=75       #Ширина верхней ступенбки
		dia=75        #Ширина диагональной доски
		shi=100       #Ширина основного бруса
		V= 750
	angleV(lend,wid,dia,shi,V)
	lens(lend,wid2)
count()
