import math
import turtle


def draw_branch(t, length, level, angle):
    if level == 0:
        return
    t.forward(length)
    x, y = t.position()
    heading = t.heading()

    left_len = length * math.sqrt(2) / 2
    right_len = left_len

    t.left(angle)
    draw_branch(t, left_len, level - 1, angle)

    t.penup()
    t.setposition(x, y)
    t.setheading(heading)
    t.pendown()

    t.right(angle)
    draw_branch(t, right_len, level - 1, angle)

    t.penup()
    t.setposition(x, y)
    t.setheading(heading)
    t.pendown()

    t.backward(length)


def main():
    try:
        level = int(input("Введіть рівень рекурсії: ").strip())
    except Exception:
        level = 8

    level = max(0, min(level, 14))
    screen = turtle.Screen()
    screen.title("Дерево Піфагора")
    screen.setup(width=1000, height=800)

    t = turtle.Turtle()
    t.hideturtle()
    t.speed(0)
    t.pensize(2)

    t.penup()
    t.goto(0, -320)
    t.setheading(90)
    t.pendown()

    draw_branch(t, 140, level, 45)

    turtle.done()


if __name__ == "__main__":
    main()
