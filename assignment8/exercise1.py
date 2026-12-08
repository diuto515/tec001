class Elevator:
    def __init__(self, bottom: int, top_floors: int):
        self.bottom = bottom
        self.floors = top_floors
        self.current_floors = bottom

    def floor_up(self):
        if self.current_floors < self.floors:
            self.current_floors += 1
            print(f'current floor is {self.current_floors}')

    def floor_down(self):
        if self.current_floors > self.bottom:
            self.current_floors -= 1
            print(f'current floor is {self.current_floors}')

    def go_to_floor(self, floor):
        if self.bottom <= floor <= self.floors:
            while self.current_floors < floor:
                self.floor_up()
            while self.current_floors > floor:
                self.floor_down()
        else:
            print(f"Floor {floor} does not exist")


h = Elevator(1, 10)
print("Going up to floor 8:")
h.go_to_floor(8)
print("Going back to the bottom floor:")
h.go_to_floor(h.bottom)