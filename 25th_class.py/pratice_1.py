from turtle import Turtle,Screen

flag = Turtle()
print(flag)
flag.width(15)
flag.color("black")
flag.speed(1)
set=0
for x in (0,200,180,70,180):
    for y in (180,200,70,180):
        flag.setx(x)        
        flag.sety(y)
        


my_screen = Screen()
my_screen.exitonclick()
