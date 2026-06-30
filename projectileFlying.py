from scene import *
import random
import time

class GameScene(Scene):
	def setup(self):
		self.points = 0
		self.background_color = 0.09, 0.76, 0.96
		self.gameState = 'settling'
		# modes: aiming, flying, setling
		ground = SpriteNode('plf:BG_Colored_land', position=(600, 300))
		ground.x_scale = 3
		ground.y_scale = 3
		ground.alpha = 0.79
		self.add_child(ground)
		plank = SpriteNode('plf:Ground_StoneHalf', position=(200, 310))
		self.add_child(plank)
		self.char = SpriteNode('plf:AlienYellow_jump', position=(200, 400))
		#self.char.x_scale = -1
		self.add_child(self.char)
		self.char.alpha = 0.9
		self.boxes = []
		self.colors = ['#6f6972', '#7e7e7e', '#3c3c3c', '#eeeeee', '#c1c1c1', '#707070']
		for i in range(random.randint(2, 6)):
			box = SpriteNode('plf:Tile_BrickGrey', position=(1000, (i+0.4)*60))
			box.color = random.choice(self.colors)
			self.add_child(box)
			self.boxes.append(box)
		self.dragPoint = (0, 0)
		self.char.vx = 0
		self.char.vy = 0
		self.char.oldY = 0
		self.fallen = []
		self.pt = LabelNode('0', position=(40, 30), font=('Futura', 200), color='#fe7f7f', alpha=1.0, scale=0.2)
		self.add_child(self.pt)
	
	def draw(self):
		if self.gameState == 'aiming':
			stroke(0.2, 0.04, 0.41)
			stroke_weight(2)
			line(self.char.position.x, self.char.position.y-30, self.dragPoint[0], self.dragPoint[1])
	
	def reset(self):
		"""wait = Action.wait(1)
		self.run_action(wait)"""
		self.char.position=(200, 400)
		self.remove_all_actions()
		for box in self.boxes:
			box.remove_from_parent()
		wait = Action.wait(1)
		self.run_action(wait)
		self.boxes = []
		for i in range(random.randint(2, 6)):
			box = SpriteNode('plf:Tile_BrickGrey', position=(1000, (i+0.4)*60))
			box.color = random.choice(self.colors)
			self.add_child(box)
			self.boxes.append(box)
		#pass
		
	def update(self):
		if self.gameState == 'flying':
			for i in range(len(self.boxes)-1):
				if not self.boxes[i+1].frame.intersects(self.boxes[i].frame):
					if self.boxes[i+1].position.y > 60:
						self.boxes[i+1].remove_all_actions()
						move = Action.move_to(self.boxes[i+1].position.x+random.randint(-60, 60), 24, 0.1)
						self.boxes[i+1].run_action(move)
			for i in range(len(self.boxes)):
				if self.boxes[i].position.y < 61 and self.boxes.index(self.boxes[i]) != 0 and self.boxes[i] not in self.fallen:
					self.points += 1
					self.pt.text = str(self.points)
					self.fallen.append(self.boxes[i])
			self.char.vy -= 0.3
			newX = self.char.position.x + self.char.vx
			newY = self.char.position.y + self.char.vy
			if self.char.vx != 0 or self.char.vy != 0:
				if not 40<newX:
					self.char.vx = -self.char.vx*0.6
				else:
					self.char.position = (newX, self.char.position.y)
				if not 60<newY<700:
					if newY != self.char.oldY:
						self.char.vy = -self.char.vy*0.6
					else:
						self.gameState = 'settling'
						self.reset()
				else:
					self.char.position = (self.char.position.x, newY)
				n = 0
				for box in self.boxes:
					charFrame = Rect(self.char.position.x - 5, self.char.position.y - 60, 35, 45)
					if charFrame.intersects(box.frame):
						box.position = (box.position.x+6, box.position.y)
					n += 1
			else:
				self.gameState = 'settling'
				self.reset()
			if len(self.boxes) == 0:
				self.char.remove_all_actions()
				returning = Action.move_to(self.char.position.x+self.char.vx, 60, 0.3)
				self.char.run_action(returning)
				self.gameState = 'settling'
				self.reset()
			
			self.char.oldY = newY
		
	def touch_moved(self, touch):
		self.dragPoint = (touch.location.x, touch.location.y)
		if touch.location in self.char.frame:
			self.gameState = 'aiming'
			
	def touch_began(self, touch):
		pass
		
	def touch_ended(self, touch):
		if self.gameState == 'aiming':
			self.char.vx = (self.char.position.x - touch.location.x)*0.06
			self.char.vy = (self.char.position.y - touch.location.y)*0.06
			self.gameState = 'flying'

run(GameScene(), orientation=LANDSCAPE)