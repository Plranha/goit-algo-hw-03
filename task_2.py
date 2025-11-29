import turtle

depth = int(input("Введіть глибину рекурсії: "))

screen = turtle.Screen()
screen.screensize(1920,1280)
t = turtle.Turtle()
t.penup()
t.setposition(-200,-200)
t.pendown()

def koch_side(n):
    if n == 0:
        t.forward(10)
    else:
        for angle in [60,-120,60,0]:
            koch_side(n-1)
            t.left(angle)

for _ in range(3):
    koch_side(depth)
    t.left(120)

screen.mainloop()
