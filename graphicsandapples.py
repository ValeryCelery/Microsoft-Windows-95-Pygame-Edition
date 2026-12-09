"""That will act as a module to provide graphical elements."""
import pygame
pygame.init()
class Frame():
	def __init__(self, rect, surface):
		self.rect = rect
		self.surface = surface
	def draw(self):
		pygame.draw.rect(self.surface, "#c0c7c8", self.rect)
		pygame.draw.rect(self.surface, "#ffffff", (self.rect.left + 1, self.rect.top + 1, self.rect.width - 3, 1))
		pygame.draw.rect(self.surface, "#ffffff", (self.rect.left + 1, self.rect.top + 1, 1, self.rect.height - 2))
		pygame.draw.rect(self.surface, "#87888f", (self.rect.left + 1, self.rect.top + self.rect.height - 1, self.rect.width - 2, 1))
		pygame.draw.rect(self.surface, "#87888f", (self.rect.left + self.rect.width - 2, self.rect.top + 1, 1, self.rect.height - 2))
		pygame.draw.rect(self.surface, "#000000", (self.rect.left, self.rect.top + self.rect.height, self.rect.width, 1))
		pygame.draw.rect(self.surface, "#000000", (self.rect.left + self.rect.width - 1, self.rect.top, 1, self.rect.height))
class Window():
	class Windowframe(Frame):
		def __init__(self, rect, surface):
			super().__init__(rect, surface)
		def draw(self):
			super().draw()
	class TitleBar():
		active = True
		def __init__(self, rect, surface, title):
			self.rect = rect
			self.surface = surface
		def draw(self):
			if self.active == True:
				pygame.draw.rect(self.surface, "#0000a8", self.rect)
			else:
				pygame.draw.rect(self.surface, "#87888f", self.rect)
		def checkforcollision(self, mouseposition):
			return self.rect.collidepoint(mouseposition)
		def updateposition(self, updatedx, updatedy):
			self.rect.left = updatedx
			self.rect.top = updatedy
	dragging = False
	resizable = False
	def __init__(self, rect, surface, title):
		self.rect = rect
		self.surface = surface
		self.title = title
		self.titlebar = self.TitleBar(pygame.Rect(self.rect.left + 3, self.rect.top + 3, self.rect.width - 6, 18), self.surface, self.title)
		self.windowframe = self.Windowframe(self.rect, self.surface)
		self.leftedge = pygame.Rect(self.rect.left, self.rect.top, 3, self.rect.height)
		self.topedge = pygame.Rect(self.rect.left, self.rect.top, self.rect.width, 3)
		self.rightedge = pygame.Rect(self.rect.left + self.rect.width - 1, self.rect.top, 3, self.rect.height)
		self.bottomedge = pygame.Rect(self.rect.left, self.rect.top + self.rect.height - 1, self.rect.width, 3)
		self.edges = [self.leftedge, self.topedge, self.bottomedge, self.rightedge]
	def draw(self):
		self.windowframe.draw()
		self.titlebar.draw()
	def updatefocus(self):
		self.titlebar.active = True
	def updateposition(self, updatedx, updatedy):
		self.rect.left = updatedx
		self.rect.top = updatedy
		self.windowframe.rect.left = updatedx
		self.windowframe.rect.top = updatedy
		self.titlebar.rect.left = updatedx
		self.titlebar.rect.top = updatedy
		self.titlebar.updateposition(updatedx + 3, updatedy + 3)
	def resizablecheck(self):
		print(self.resizable)