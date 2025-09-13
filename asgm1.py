import turtle as tur
import colorsys as cs

tur.speed(0)
tur.width(1)
tur.bgcolor('black')

h=0
for j in range(2):
	for i in range(150):
		tur.color(cs.hsv_to_rgb(h,1,1))
		tur.circle(10+(i*1))
		h+=0.01
		tur.right(60)
tur.hideturtle()


tur.reset()

tur.speed(0)
tur.delay(0)
tur.bgcolor('black')
tur.pencolor('white')

a=100
b=80
c=60
r1=8
r2=7
r3=6

for i in range(15):
	tur.forward(a)
	tur.right(80)
	for i in range(6):
		tur.forward(r1)
		tur.dot(1)
		tur.backward(r1)
		tur.left(30)
	tur.left(260)
	tur.backward(a)
	tur.left(8)
	
	tur.forward(b)
	tur.right(80)
	for i in range(6):
		tur.forward(r2)
		tur.dot(1)
		tur.backward(r2)
		tur.left(30)
	tur.left(260)
	tur.backward(b)
	tur.left(8)

	tur.forward(c)
	tur.right(80)
	for i in range(6):
		tur.forward(r3)
		tur.dot(1)
		tur.backward(r3)
		tur.left(30)
	tur.left(260)
	tur.backward(c)
	tur.left(8)

tur.pensize(3)
tur.right(80)
tur.circle(-600,40)



tur.hideturtle()
tur.done()
