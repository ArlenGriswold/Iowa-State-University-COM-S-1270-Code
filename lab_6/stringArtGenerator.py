# Arlen Griswold            3-24-2026
# Lab number 6
# Description: This program generates instruction letters and uses py5
# to create random art on the canvas.

# Imports
import py5
import random


# Function 2 (Generate Instructions)
def generate_instructions(steps):
    route = ""

    for i in range(1, steps + 1):
        move = random.choice(["M", "O", "V", "E"])
        route += move

        if i % 3 == 0:
            route += "C"

        if i % 6 == 0:
            route += "S"

        if i % 13 == 0:
            route += "T"

    return route

# Instructions:
# M: Move the current drawing UP on the canvas
# O: Move the current drawing DOWN on the canvas
# V: Move the current drawing LEFT on the canvas
# E: Move the current drawing RIGHT on the canvas
# C: Draws circle
# S: Draws square
# T: Teleports the drawing to a random location


# Function 1 (Setup)
def setup():
    py5.size(600, 600)
    py5.background(128, 0, 128)
    py5.rect_mode(py5.CENTER)

    originX = py5.width // 2
    originY = py5.height // 2

    stepSize = 20
    shapeSize = 60

    steps = 100
    instructions = generate_instructions(steps)

    # print(instructions)
    # print("Length:", len(instructions))

    for char in instructions:
        if char == "M":
            originY -= stepSize
        elif char == "O":
            originY += stepSize
        elif char == "V":
            originX -= stepSize
        elif char == "E":
            originX += stepSize
        elif char == "C":
            py5.fill(255, 165, 0) #orange
            py5.circle(originX, originY, shapeSize)
        elif char == "S":
            py5.fill(0, 100, 200) #blue
            py5.square(originX, originY, shapeSize)
        elif char == "T":
            originX = random.randint(0, py5.width)
            originY = random.randint(0, py5.height)

    py5.no_loop()



if __name__ == "__main__":
    py5.run_sketch()
