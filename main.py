import pygame, sys, subprocess, pyautogui, tifffile
hostscreenres_w, hostscreenres_h = pyautogui.resolution()
from graphicsandapples import *
# ------------------------------ #
# 			  start				 #
# ------------------------------ #
if sys.argv[0] == "--cli_help":
	with open("file:////home/valery/Windows 95 made in Pygame/help.md", "r") as File:
		print(File.read())
	sys.exit()
pygame.init()
clock = pygame.time.Clock()
setfps = 60
debugmode = False
if "--debug" in sys.argv:
	debugmode = True
if debugmode == True:
	screen = pygame.display.set_mode((800,600))
else:
	screen = pygame.display.set_mode((hostscreenres_w, hostscreenres_w), pygame.FULLSCREEN)
pygame.display.set_caption("WindowsPY 95 (UNDER CONSTRUCTION)")
crewinx = 100
crewiny = 100
windowslist = []
collideswithpointer = []
hitwindow = False
def topmostwindow(mouse_position):
	for index in range(len(windowslist) - 1, -1, -1):
		if windowslist[index].rect.collidepoint(mouse_position):
			return index
	return None
# ------------------------------ #
# 			   loop              #
# ------------------------------ #
while True:
	mousepos = pygame.mouse.get_pos()
	mousex, mousey = pygame.mouse.get_pos()
	mousebuttons = pygame.mouse.get_pressed()
	# ------------------------------ #
	# 		   pygame event          #
	# ------------------------------ #
	try:
		for i in pygame.event.get():
			if i.type == pygame.QUIT:
				pygame.quit()
				sys.exit()
			# ------------------------------ #
			# 		    key events           #
			# ------------------------------ #
			elif i.type == pygame.KEYDOWN:
				if i.key == pygame.K_u: # letter 'u' stands for 'update'
					pygame.quit()
					subprocess.run(["python", "main.py"]) # assuming the virtual environment is set up
					sys.exit()
				elif i.key == pygame.K_ESCAPE:
					pygame.quit()
					sys.exit()
				elif i.key == pygame.K_a: # add a window (temporary)
					windowslist.append(Window(pygame.Rect(crewinx,crewiny,100,100), screen, "Hello, world!"))
					crewinx += 25
					crewiny += 25
					if (crewinx and crewiny) >= 225:
						crewinx = 100
						crewiny = 100
					hitwindow = True
			# ------------------------------ #
			# 		   mouse events          #
			# ------------------------------ #
			elif i.type == pygame.MOUSEBUTTONDOWN:
				if i.button == 1:
					window = topmostwindow(mousepos)
					if window != None:
						hitwindow = True
						clicked = windowslist.pop(window)
						windowslist.append(clicked)
					else:
						hitwindow = False
						list(reversed(windowslist))[0].titlebar.active = False
					if list(reversed(windowslist))[0].titlebar.checkforcollision(mousepos) == True and hitwindow == True:
						list(reversed(windowslist))[0].dragging = True
						list(reversed(windowslist))[0].drag_offset_left = list(reversed(windowslist))[0].rect.left - mousex
						list(reversed(windowslist))[0].drag_offset_top = list(reversed(windowslist))[0].rect.top - mousey
					for edgesindex in range(len(list(reversed(windowslist))[0].edges) - 1, -1, -1):
						if list(reversed(windowslist))[0].edges[edgesindex].collidepoint(mousepos):
							list(reversed(windowslist))[0].resizablecheck() 
			elif i.type == pygame.MOUSEBUTTONUP:
				list(reversed(windowslist))[0].dragging = False
				list(reversed(windowslist))[0].resizable = False
			elif i.type == pygame.MOUSEMOTION: # detects mouse motion
				if list(reversed(windowslist))[0].dragging == True: # if the top-most window is being dragged:
					# the next following lines of code were borrowed from old code #
					newx = mousex + list(reversed(windowslist))[0].drag_offset_left
					newy = mousey + list(reversed(windowslist))[0].drag_offset_top
					list(reversed(windowslist))[0].updateposition(newx, newy)
		screen.fill("#ffffff")
		# ------------------------------ #
		# 		 window draw loop        #
		# ------------------------------ #
		for windows in windowslist:
			windows.draw() # draws windows
			if windows != list(reversed(windowslist))[0]: # if any of the windows is not the most top-most:
				windows.titlebar.active = False # they're considered inactive
			else:
				if hitwindow == False: # if `hitwindow` didnt turn "True" yet:
					windows.titlebar.active = False # consider all the windows inactive
				else:
					windows.titlebar.active = True # consider the top-most window active		
		clock.tick(setfps)
		pygame.display.flip()
	except Exception as e:
		print(f"FATAL BUGBITE! Details: {e.__repr__()}\nIf it keeps crashing like that, please report to this email: contact.vqlerycqlery@gmail.com")
		if "--noerr" in sys.argv:
			continue
		else:
			sys.exit()