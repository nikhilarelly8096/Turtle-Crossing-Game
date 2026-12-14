from turtle import Screen
import time
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard

screen = Screen()
screen.setup(width= 600, height= 600)
screen.tracer(0)
screen.title("Turtle crossing Game")

player = Player()
car_manager =  CarManager()
scoreboard = Scoreboard()

screen.listen()
screen.onkeypress(player.go_up, "Up")

game_is_on = True

while game_is_on:
    time.sleep(0.1)
    screen.update()

    #create a new car
    car_manager.create_car()

    #move all car
    car_manager.move_cars()

    #detect collision with cars()
    for car in car_manager.all_cars:
        if car.distance(player)<20:
            scoreboard.game_over()
            game_is_on = False


    #detect successful crossing 
    if player.is_at_finish_line():
        player.go_to_start()
        car_manager.level_Up()
        scoreboard.increase_level()

screen.exitonclick()
