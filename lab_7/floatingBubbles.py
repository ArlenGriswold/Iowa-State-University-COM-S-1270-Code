# Arlen Griswold        3-30-2026
# Desc


# imports
import py5
import random

# Bubbles X and Y coordinates (global)
listX = []
listY = []
numberofBubbles = 20
def setup():
    # Window
    py5.size(600, 800)
    for i in range(numberofBubbles):
        listX.append(random.randint(0, py5.width))
        listY.append(random.randint(0, py5.height))


def draw():
    # Set background
    py5.background(0, 0, 100)
    for i in range(numberofBubbles):
        # Draw circle
        py5.circle(listX[i], listY[i], 20) #(x, y, diameter)
        listY[i] = listY[i] - 1
        if listY[i] < 0:
            listY[i] = py5.height
            listX[i] = random.randint(0, py5.width)
            


if __name__ == "__main__":
    py5.run_sketch()

