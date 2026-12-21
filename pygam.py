import pygame

pygame.init()

class Game:
    def __init__(self):
        self.screen = pygame.display.set_mode((800,600))
        self.rect = pygame.Rect(100,100,50,50)
        self.speed = 1.5
        self.rect.midbottom = (400,600)
        
        pygame.display.set_caption("Game")

    def run(self):
        running = True

        while running:
            for event in pygame.event.get():
                if event.type ==pygame.QUIT:
                    running = False
                
            keys = pygame.key.get_pressed()
            
            if keys[pygame.K_a]:
                self.rect.x-=self.speed
            if keys[pygame.K_d]:
                self.rect.x+=self.speed
            # keeps the rect inside the window 
            self.rect.clamp_ip(self.screen.get_rect())
      
            self.screen.fill((230,230,230))
            pygame.draw.rect(self.screen,(230,0,0),self.rect)
            pygame.display.flip()
        
        pygame.quit()


game=Game()
game.run()