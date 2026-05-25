import turtle

class Figure:
    def __init__(self, x=0, y=0):
        self.x = x
        self.y = y

    def setPosition(self, x, y):
        self.x = x
        self.y = y

    def show(self):
        self.draw("black")

    def hide(self):
        self.draw("white")

    def draw(self, color):
        pass

class Cross(Figure):
    def draw(self, color):
        turtle.pencolor(color)
        turtle.pensize(3)
        turtle.penup()
        size = 35
        turtle.goto(self.x - size, self.y + size)
        turtle.pendown()
        turtle.goto(self.x + size, self.y - size)
        turtle.penup()
        turtle.goto(self.x - size, self.y - size)
        turtle.pendown()
        turtle.goto(self.x + size, self.y + size)
        turtle.penup()

class Nought(Figure):
    def draw(self, color):
        turtle.pencolor(color)
        turtle.pensize(3)
        turtle.penup()
        radius = 35
        turtle.goto(self.x, self.y - radius)
        turtle.pendown()
        turtle.circle(radius)
        turtle.penup()


class Board(Figure):
    def draw(self, color):
        turtle.pencolor(color)
        turtle.pensize(3)
        turtle.penup()

        for x in [-50, 50]:
            turtle.goto(self.x + x, self.y + 150)
            turtle.pendown()
            turtle.goto(self.x + x, self.y - 150)
            turtle.penup()

        for y in [-50, 50]:
            turtle.goto(self.x - 150, self.y + y)
            turtle.pendown()
            turtle.goto(self.x + 150, self.y + y)
            turtle.penup()

board_state = [[None, None, None] for _ in range(3)]
current_turn = "X"

def get_cell_center(col, row):
    x = (col - 1) * 100
    y = (1 - row) * 100
    return x, y

def on_click(x, y):
    global current_turn

    if x < -150 or x > 150 or y < -150 or y > 150:
        return

    col = int((x + 150) // 100)
    row = int((150 - y) // 100)

    if col > 2: col = 2
    if row > 2: row = 2

    if board_state[row][col] is None:
        board_state[row][col] = current_turn
        center_x, center_y = get_cell_center(col, row)

        if current_turn == "X":
            fig = Cross()
            fig.setPosition(center_x, center_y)
            fig.show()
            current_turn = "O"
        else:
            fig = Nought()
            fig.setPosition(center_x, center_y)
            fig.show()
            current_turn = "X"

        turtle.update()


turtle.speed(0)
turtle.hideturtle()

game_board = Board()
game_board.show()
turtle.update()

turtle.onscreenclick(on_click)
turtle.listen()

turtle.done()