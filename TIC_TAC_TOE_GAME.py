# Tic-Tac-Toe game using pygame
# Two players (X and O) take turns clicking on a 3x3 board.
# The game ends when a player gets three in a row, column or diagonal,
# or when all nine cells are filled (draw).
#importing the required libraries

import pygame as pg
import sys
import time
from pygame.locals import *

#initializing global variables

XO ='X'
winner = None
draw = None

#storing width and height of the game window

width_for_gamewindow = 400
height_for_gamewindow = 400

#setting background color

color_bg = (255,255,255)

line_color = (0,0,0)

#setting a 3*3 board as a list of lists, None means the cell is empty
board=[[None]*3,[None]*3,[None]*3]

#-----------------------------
#  designing the game display
#-----------------------------
#initializing the pygame window
pg.init()
#setting the fps manually
fps=30
#Time tracking
clock = pg.time.Clock()
#Building the infrastructure of the display
screen = pg.display.set_mode((width_for_gamewindow , height_for_gamewindow+100),0,32)
# Setting caption

pg.display.set_caption('Tic-Tac-Toe')

#Loading the images as python object

starting_window = pg.image.load('cover_image.png')
X_img = pg.image.load('X_image.png')
O_img = pg.image.load('Zero_image.png')
#transforming the images size according to window height and length
starting_window = pg.transform.scale(starting_window, (width_for_gamewindow, height_for_gamewindow + 100))
X_img = pg.transform.scale(X_img, (80, 80))
O_img = pg.transform.scale(O_img, (80, 80))

#functions start
#----------------------------------------------
#function for draw the lines at the beginning
#----------------------------------------------
def game_initiating_window():
    screen.blit(starting_window,(0,0))
    #Updating the display
    pg.display.update()
    time.sleep(3)
    screen.fill(color_bg)
    #Drawing vertical lines
    pg.draw.line(screen,line_color,(width_for_gamewindow/3,0),(width_for_gamewindow/3,height_for_gamewindow),7)
    pg.draw.line(screen,line_color,((width_for_gamewindow/3)*2,0),((width_for_gamewindow/3)*2,height_for_gamewindow),7)
    #Drawing horizontal lines
    pg.draw.line(screen,line_color,(0,height_for_gamewindow/3),(width_for_gamewindow,height_for_gamewindow/3),7)
    pg.draw.line(screen,line_color,(0,(height_for_gamewindow/3)*2),(width_for_gamewindow,(height_for_gamewindow/3)*2),7)
    draw_status() 
#------------------------------------------------------------------------
#function for showing whose turn it is, who the winner is, or draw status
#------------------------------------------------------------------------
def draw_status():
       #calling the global variable draw
       global draw
       if winner is None:
             status = XO.upper()+"'s Turn"
       else:
             status = winner.upper()+' won!'
       if draw:
             status = 'Game Draw'

       font = pg.font.Font(None,30)
       text = font.render(status,True,(255,255,255))
       #.fill() function is used to fill the rectangle part with black color
       #where status will be shown
       screen.fill((0,0,0),(0,400,400,100))
       text_rect = text.get_rect(center=(width_for_gamewindow/2,500-50))
       screen.blit(text,text_rect)
       #pygame.display.update() function is used 
       #to show the converted status images
       pg.display.update()
#-------------------------------------------------
#function for getting the winner and if game draw
#-------------------------------------------------
def check_win():
    global winner,board,draw
    #check horizontal winners
    for row in range(3):
        if((board[row][0] == board[row][1] == board[row][2]) and (board[row][0] is not None)):
            winner = board[row][0]
            pg.draw.line(screen, (250, 0, 0),
                         (0, (row + 1)*height_for_gamewindow / 3 - height_for_gamewindow / 6),
                         (width_for_gamewindow, (row + 1)*height_for_gamewindow / 3 - height_for_gamewindow / 6),
                         4)
            break
    #check vertical winners
    for col in range(3):
        if ((board[0][col]==board[1][col]==board[2][col]) and (board[0][col] is not None)):
            winner = board[0][col]
            pg.draw.line(screen, (250, 0, 0), ((col + 1) * width_for_gamewindow / 3 - width_for_gamewindow / 6, 0),
                                 ((col + 1) * width_for_gamewindow / 3 - width_for_gamewindow / 6, height_for_gamewindow), 4)
            break
    # check for diagonal winners
    if (board[0][0] == board[1][1] == board[2][2]) and (board[0][0] is not None):

        # game won diagonally left to right
        winner = board[0][0]
        pg.draw.line(screen, (250, 70, 70), (50, 50), (350, 350), 4)

    if (board[0][2] == board[1][1] == board[2][0]) and (board[0][2] is not None):

        # game won diagonally right to left
        winner = board[0][2]
        pg.draw.line(screen, (250, 70, 70), (350, 50), (50, 350), 4)
#used instead of manual loop
#inner all:if all box in row is filled then return True
#other all sees if all the rows are filled
    if(all([all(row) for row in board]) and winner is None):
        draw = True

    draw_status()
#---------------------------------------------------------------------
#function for setting position of xo(where x and o images will be shown) 
#---------------------------------------------------------------------
def drawXO(row, col):
    global board, XO
# row (1-3) decides the vertical position, col (1-3) decides the horizontal position
# each image is placed 30 pixels inside its cell so it doesn't touch the lines
    
    if row == 1:
        posx = 30

    
    if row == 2:

        
        posx = width_for_gamewindow / 3 + 30

    if row == 3:
        posx = width_for_gamewindow / 3 * 2 + 30

    if col == 1:
        posy = 30

    if col == 2:
        posy = height_for_gamewindow / 3 + 30

    if col == 3:
        posy = height_for_gamewindow / 3 * 2 + 30

    # setting up the required board
    # value to display
    board[row-1][col-1] = XO

    if(XO == 'x'):

        # passing x_img over the screen
        # at a coordinate position of
        # (pos_y, posx) defined in the
        # above code
        screen.blit(X_img, (posy, posx))
        XO = 'o'

    else:
        screen.blit(O_img, (posy, posx))
        XO = 'x'
    pg.display.update()
#------------------------------------------
#function for getting position of user click
#------------------------------------------
def user_click():
    # position of the mouse at the moment of the click
    x, y = pg.mouse.get_pos()

    # x decides the column (left to right)
    if(x < width_for_gamewindow / 3):
        col = 1

    elif (x < width_for_gamewindow / 3 * 2):
        col = 2

    elif(x < width_for_gamewindow):
        col = 3

    else:
        col = None

    # y decides the row (top to bottom)
    # the status bar (y >= 400) is outside the board, so row becomes None
    if(y < height_for_gamewindow / 3):
        row = 1

    elif (y < height_for_gamewindow / 3 * 2):
        row = 2

    elif(y < height_for_gamewindow):
        row = 3

    else:
        row = None

    #This condition will draw x or o on the position
    #where user clicks
    #by calling drawX0() AND check_win() funtions
    if(row and col and board[row-1][col-1] is None):
        global XO

        drawXO(row, col)
        check_win()
#-----------------------
#function for game reset
#-----------------------
def reset_game():
    global board, winner, XO, draw
    time.sleep(3)
    XO = 'x'
    draw = False
    winner = None
    board = [[None]*3, [None]*3, [None]*3]
    game_initiating_window()

game_initiating_window()
#==============================================
#Infinite Loop till the user don't want to exit
#==============================================
while(True):
    for event in pg.event.get():

        if event.type == QUIT:
            pg.quit()
            sys.exit()

        elif event.type == MOUSEBUTTONDOWN:
            user_click()

            if(winner or draw):
                reset_game()

    pg.display.update()
    clock.tick(fps)