from turtle import Turtle,Screen

flag=Turtle()
flag.width(12)
flag.color("black")
flag.setpos(0,180)
flag.color("orange")
flag.speed(2)


for i in ("black","green","black"):
    for x in (100,60):       
                flag.width(5)
                flag.forward(x)
                flag.right(90)
                flag.color(i)

#for x in ()
 #   for y in ()


my_bord=Screen()
my_bord.exitonclick()