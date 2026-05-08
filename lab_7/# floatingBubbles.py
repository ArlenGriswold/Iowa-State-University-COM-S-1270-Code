# floatingBubbles.py


# imports
import py5
import random

# Bubbles X and Y coordinates (global)
listX = []
listY = []
def setup():
    # Window
    py5.size(600, 400)
    for i in range(0, 10):
        listX.append(random.randint(0, 600))
        listY.append(random.randint(0, 400))


def draw():
    # Set background
    py5.background(0, 0, 100)
    for i in range(0, 10):
        # Draw circle
        py5.circle(listX[i], listY[i], 20) #(x, y, diameter)
        listY[i] = listY[i] - 1
        if listY[i] < 0:
            listY[i] = 400
            listX[i] = random.randint(0, 600)
            



if __name__ == "__main__":
    py5.run_sketch()

