#Teste de visualização 
import turtle

turtle.speed(0)
turtle.bgcolor('black')  
turtle.pencolor('green')     

def square(x, y):
    for j in range(4):
        turtle.forward(x)
        turtle.right(y)  

for i in range(80):     
    square(110, 90)
    turtle.right(2)
    turtle.circle(50)        
    turtle.right(50)

turtle.hideturtle()      
turtle.done()