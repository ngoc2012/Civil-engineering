import turtle

def tree(branchLen,t):
    if branchLen > 5:
        t.forward(branchLen)
        # it rotates in-place 20 degrees clockwise
        t.right(20)
        tree(branchLen-15,t)
        t.left(40)
        tree(branchLen-15,t)
        t.right(20)
        t.backward(branchLen)

def main():
    t = turtle.Turtle()
    myWin = turtle.Screen()
    # it rotates in-place 90 degrees counterclockwise
    t.left(90)
    # Pull the pen up – "no drawing" when moving.
    t.up()
    # Get back 100 (without drawing)
    t.backward(100)
    # Pull the pen down – drawing when moving
    t.down()
    t.color("green")
    # tree(75,t)
    myWin.exitonclick()

main()
