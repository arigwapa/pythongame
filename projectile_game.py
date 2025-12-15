import pygame
import math
import random

# Initialize Pygame
pygame.init()

# Constants
SCREEN_WIDTH = 1200
SCREEN_HEIGHT = 700
FPS = 60
GRAVITY = 0.5
GROUND_HEIGHT = 50

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
BROWN = (139, 69, 19)
GRAY = (128, 128, 128)
ORANGE = (255, 165, 0)
SKY_BLUE = (135, 206, 235)
PURPLE = (128, 0, 128)
PINK = (255, 192, 203)
CYAN = (0, 255, 255)
LIME = (0, 255, 0)
SILVER = (192, 192, 192)
DARK_GRAY = (64, 64, 64)
PEACH = (255, 218, 185)

# Bullet Types Configuration
# Weight affects gravity: heavier = falls faster
# Format: (name, weight_multiplier, radius, color, trail_color)
BULLET_TYPES = {
    'human': {
        'name': 'Human',
        'weight': 1.0,  # Medium weight
        'gravity_mult': 1.0,
        'radius': 7,
        'color': PEACH,
        'trail_color': (255, 200, 150),
        'air_resistance': 1.0
    },
    'tires': {
        'name': 'Tires',
        'weight': 0.7,  # Light weight
        'gravity_mult': 0.8,
        'radius': 8,
        'color': BLACK,
        'trail_color': (50, 50, 50),
        'air_resistance': 1.2
    },
    'iron': {
        'name': 'Iron Ball',
        'weight': 2.5,  # Heavy
        'gravity_mult': 1.8,
        'radius': 6,
        'color': SILVER,
        'trail_color': (200, 200, 200),
        'air_resistance': 0.7
    },
    'rock': {
        'name': 'Rock',
        'weight': 2.0,  # Heavy
        'gravity_mult': 1.5,
        'radius': 7,
        'color': DARK_GRAY,
        'trail_color': (100, 100, 100),
        'air_resistance': 0.8
    },
    'balloon': {
        'name': 'Balloon',
        'weight': 0.3,  # Very light
        'gravity_mult': 0.5,
        'radius': 9,
        'color': RED,
        'trail_color': (255, 100, 100),
        'air_resistance': 1.5
    },
    'cannonball': {
        'name': 'Cannonball',
        'weight': 3.0,  # Very heavy
        'gravity_mult': 2.0,
        'radius': 8,
        'color': DARK_GRAY,
        'trail_color': (80, 80, 80),
        'air_resistance': 0.6
    },
    'basketball': {
        'name': 'Basketball',
        'weight': 0.8,  # Medium-light
        'gravity_mult': 0.9,
        'radius': 8,
        'color': ORANGE,
        'trail_color': (255, 200, 0),
        'air_resistance': 1.1
    },
    'feather': {
        'name': 'Feather',
        'weight': 0.1,  # Extremely light
        'gravity_mult': 0.3,
        'radius': 5,
        'color': WHITE,
        'trail_color': (250, 250, 250),
        'air_resistance': 2.0
    }
}

# List of bullet type keys for easy cycling
BULLET_TYPE_KEYS = list(BULLET_TYPES.keys())

class Projectile:
    def __init__(self, x, y, speed, angle, bullet_type='human'):
        self.start_x = x
        self.start_y = y
        self.x = x
        self.y = y
        self.bullet_type_key = bullet_type
        self.bullet_data = BULLET_TYPES.get(bullet_type, BULLET_TYPES['human'])
        
        # Use bullet type properties
        self.radius = self.bullet_data['radius']
        # Gravity affected by bullet weight
        self.gravity = GRAVITY * self.bullet_data['gravity_mult']
        self.weight = self.bullet_data['weight']
        self.air_resistance = self.bullet_data['air_resistance']
        self.trail = []  # Store positions for trail effect
        
        # Convert angle to radians for math functions
        rads = math.radians(angle)
        
        # Calculate initial velocities
        # Negative for y because Pygame Y coordinates increase downward
        self.x_vel = speed * math.cos(rads)
        self.y_vel = -speed * math.sin(rads)
        
        self.active = True
        
    def update(self, wind=0):
        if not self.active:
            return (self.x, self.y)
        
        # Apply wind to horizontal velocity (affects lighter objects more)
        wind_effect = wind * (1.0 / self.weight)
        self.x_vel += wind_effect
        
        # Apply air resistance (higher air_resistance value = more drag = slower)
        # Invert the relationship: higher air_resistance means less velocity retention
        drag_factor = 1.0 / (1.0 + self.air_resistance * 0.0001)  # Subtle air resistance
        self.x_vel *= drag_factor
        
        # Apply gravity to vertical velocity
        self.y_vel += self.gravity
        
        # Update position
        self.x += self.x_vel
        self.y += self.y_vel
        
        # Add current position to trail (limit trail length)
        self.trail.append((int(self.x), int(self.y)))
        max_trail = 50 if self.weight > 1.0 else 80  # Lighter objects have longer trails
        if len(self.trail) > max_trail:
            self.trail.pop(0)
        
        # Check if projectile is off screen or hit ground
        if self.y > SCREEN_HEIGHT - GROUND_HEIGHT:
            self.active = False
        if self.x < 0 or self.x > SCREEN_WIDTH:
            self.active = False
        if self.y < 0:
            self.active = False
            
        return (self.x, self.y)
    
    def draw(self, screen):
        if not self.active:
            return
            
        trail_color = self.bullet_data['trail_color']
        
        # Draw trail with bullet-specific color
        for i, (trail_x, trail_y) in enumerate(self.trail):
            # Fade effect for trail
            if len(self.trail) > 0:
                fade_ratio = i / len(self.trail)
                alpha = int(255 * fade_ratio)
                trail_radius = max(1, int(self.radius * fade_ratio))
                if 0 <= trail_x <= SCREEN_WIDTH and 0 <= trail_y <= SCREEN_HEIGHT:
                    # Create faded trail color
                    faded_color = tuple(min(255, max(0, int(c * fade_ratio))) for c in trail_color)
                    pygame.draw.circle(screen, faded_color, (trail_x, trail_y), trail_radius)
        
        # Draw projectile with bullet-specific color
        if 0 <= self.x <= SCREEN_WIDTH and 0 <= self.y <= SCREEN_HEIGHT:
            color = self.bullet_data['color']
            pygame.draw.circle(screen, color, (int(self.x), int(self.y)), self.radius)
            # Draw a subtle highlight
            highlight_radius = max(2, self.radius - 2)
            highlight_color = tuple(min(255, c + 30) for c in color)
            pygame.draw.circle(screen, highlight_color, (int(self.x), int(self.y)), highlight_radius)

class Cannon:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.base_radius = 20
        self.barrel_length = 50
        self.angle = 45  # Degrees
        self.power = 30  # Initial speed
        self.max_power = 100
        self.min_power = 10
        self.selected_bullet_type = 'human'  # Default bullet type
        self.bullet_type_index = 0  # Index for cycling through bullet types
        
    def adjust_angle(self, delta):
        self.angle = max(0, min(90, self.angle + delta))
    
    def adjust_power(self, delta):
        self.power = max(self.min_power, min(self.max_power, self.power + delta))
    
    def select_bullet_type(self, bullet_type_key):
        """Select a bullet type by key"""
        if bullet_type_key in BULLET_TYPES:
            self.selected_bullet_type = bullet_type_key
            self.bullet_type_index = BULLET_TYPE_KEYS.index(bullet_type_key)
    
    def cycle_bullet_type(self, direction=1):
        """Cycle through available bullet types"""
        self.bullet_type_index = (self.bullet_type_index + direction) % len(BULLET_TYPE_KEYS)
        self.selected_bullet_type = BULLET_TYPE_KEYS[self.bullet_type_index]
    
    def fire(self):
        rads = math.radians(self.angle)
        start_x = self.x + math.cos(rads) * self.barrel_length
        start_y = self.y - math.sin(rads) * self.barrel_length
        return Projectile(start_x, start_y, self.power, self.angle, self.selected_bullet_type)
    
    def draw(self, screen):
        # Draw cannon base
        pygame.draw.circle(screen, GRAY, (self.x, self.y), self.base_radius)
        pygame.draw.circle(screen, BLACK, (self.x, self.y), self.base_radius, 2)
        
        # Draw cannon barrel
        rads = math.radians(self.angle)
        end_x = self.x + math.cos(rads) * self.barrel_length
        end_y = self.y - math.sin(rads) * self.barrel_length
        
        pygame.draw.line(screen, GRAY, (self.x, self.y), (end_x, end_y), 15)
        pygame.draw.line(screen, BLACK, (self.x, self.y), (end_x, end_y), 3)
        
        # Draw power indicator
        power_bar_width = 100
        power_bar_height = 10
        power_bar_x = self.x - power_bar_width // 2
        power_bar_y = self.y + self.base_radius + 10
        
        # Background
        pygame.draw.rect(screen, BLACK, (power_bar_x - 2, power_bar_y - 2, 
                                        power_bar_width + 4, power_bar_height + 4))
        # Fill based on power
        power_fill = int((self.power / self.max_power) * power_bar_width)
        pygame.draw.rect(screen, GREEN, (power_bar_x, power_bar_y, power_fill, power_bar_height))
        
        # Draw current bullet preview
        bullet_data = BULLET_TYPES[self.selected_bullet_type]
        bullet_preview_x = self.x - 15
        bullet_preview_y = self.y - self.base_radius - 35
        
        # Draw bullet icon
        pygame.draw.circle(screen, bullet_data['color'], (bullet_preview_x, bullet_preview_y), 
                          min(bullet_data['radius'], 10))

class Target:
    def __init__(self, x, y, radius=30):
        self.x = x
        self.y = y
        self.radius = radius
        self.hit = False
        
    def check_collision(self, projectile):
        if projectile.active:
            distance = math.sqrt((projectile.x - self.x)**2 + (projectile.y - self.y)**2)
            if distance < self.radius + projectile.radius:
                self.hit = True
                return True
        return False
    
    def draw(self, screen):
        if not self.hit:
            # Draw target rings
            colors = [RED, WHITE, RED, WHITE, RED]
            for i, color in enumerate(colors):
                radius = self.radius - (i * (self.radius // 5))
                if radius > 0:
                    pygame.draw.circle(screen, color, (self.x, self.y), radius)
            pygame.draw.circle(screen, BLACK, (self.x, self.y), self.radius, 2)
        else:
            # Draw explosion effect
            pygame.draw.circle(screen, YELLOW, (self.x, self.y), self.radius + 10)
            pygame.draw.circle(screen, ORANGE, (self.x, self.y), self.radius + 5)

class Game:
    def __init__(self):
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Projectile Motion Game")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.Font(None, 36)
        self.small_font = pygame.font.Font(None, 24)
        
        # Game objects
        self.cannon = Cannon(100, SCREEN_HEIGHT - GROUND_HEIGHT - 20)
        self.projectile = None
        self.target = Target(SCREEN_WIDTH - 200, SCREEN_HEIGHT - GROUND_HEIGHT - 150, 35)
        self.wind = 0  # Wind force (can be adjusted)
        self.shots = 0
        self.hits = 0
        
    def handle_input(self):
        keys = pygame.key.get_pressed()
        
        # Angle adjustment
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            self.cannon.adjust_angle(0.5)
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            self.cannon.adjust_angle(-0.5)
        
        # Power adjustment
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.cannon.adjust_power(0.5)
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.cannon.adjust_power(-0.5)
        
        # Fire projectile
        if keys[pygame.K_SPACE]:
            if self.projectile is None or not self.projectile.active:
                self.projectile = self.cannon.fire()
                self.shots += 1
    
    def update(self):
        if self.projectile and self.projectile.active:
            self.projectile.update(self.wind)
            
            # Check collision with target
            if self.target.check_collision(self.projectile):
                self.projectile.active = False
                self.hits += 1
                # Create new target after a hit
                pygame.time.wait(500)
                self.target = Target(
                    random.randint(SCREEN_WIDTH // 2, SCREEN_WIDTH - 100),
                    random.randint(100, SCREEN_HEIGHT - GROUND_HEIGHT - 200),
                    35
                )
                self.projectile = None
    
    def draw_background(self):
        # Sky
        self.screen.fill(SKY_BLUE)
        
        # Ground
        ground_rect = pygame.Rect(0, SCREEN_HEIGHT - GROUND_HEIGHT, SCREEN_WIDTH, GROUND_HEIGHT)
        pygame.draw.rect(self.screen, GREEN, ground_rect)
        
        # Ground details
        for i in range(0, SCREEN_WIDTH, 50):
            pygame.draw.line(self.screen, (0, 100, 0), 
                           (i, SCREEN_HEIGHT - GROUND_HEIGHT),
                           (i + 25, SCREEN_HEIGHT - GROUND_HEIGHT - 5), 2)
    
    def draw_ui(self):
        # Draw angle and power info
        angle_text = self.small_font.render(f"Angle: {self.cannon.angle:.1f}°", True, BLACK)
        power_text = self.small_font.render(f"Power: {self.cannon.power:.1f}", True, BLACK)
        wind_text = self.small_font.render(f"Wind: {self.wind:.2f}", True, BLACK)
        shots_text = self.small_font.render(f"Shots: {self.shots}", True, BLACK)
        hits_text = self.small_font.render(f"Hits: {self.hits}", True, BLACK)
        accuracy = (self.hits / self.shots * 100) if self.shots > 0 else 0
        accuracy_text = self.small_font.render(f"Accuracy: {accuracy:.1f}%", True, BLACK)
        
        # Bullet type info
        bullet_data = BULLET_TYPES[self.cannon.selected_bullet_type]
        bullet_name_text = self.small_font.render(f"Bullet: {bullet_data['name']}", True, BLACK)
        bullet_weight_text = self.small_font.render(f"Weight: {bullet_data['weight']:.1f}x", True, BLACK)
        
        self.screen.blit(angle_text, (10, 10))
        self.screen.blit(power_text, (10, 35))
        self.screen.blit(wind_text, (10, 60))
        self.screen.blit(bullet_name_text, (10, 85))
        self.screen.blit(bullet_weight_text, (10, 110))
        self.screen.blit(shots_text, (10, 135))
        self.screen.blit(hits_text, (10, 160))
        self.screen.blit(accuracy_text, (10, 185))
        
        # Instructions
        instructions = [
            "Controls:",
            "UP/DOWN or W/S - Adjust Angle",
            "LEFT/RIGHT or A/D - Adjust Power",
            "Q/E - Change Bullet Type",
            "1-8 - Select Bullet (1=Human,2=Tires,etc)",
            "SPACE - Fire",
            "R - Reset Game"
        ]
        y_offset = SCREEN_HEIGHT - 175
        for i, instruction in enumerate(instructions):
            text = self.small_font.render(instruction, True, BLACK)
            self.screen.blit(text, (SCREEN_WIDTH - 280, y_offset + i * 25))
        
        # Draw bullet selection menu
        self.draw_bullet_menu()
    
    def draw_bullet_menu(self):
        """Draw a menu showing available bullet types"""
        menu_x = SCREEN_WIDTH - 270
        menu_y = 10
        menu_title = self.small_font.render("Available Bullets:", True, BLACK)
        self.screen.blit(menu_title, (menu_x, menu_y))
        
        # Draw bullet types with selection indicator
        for i, (key, bullet_data) in enumerate(BULLET_TYPES.items()):
            y_pos = menu_y + 30 + (i * 25)
            is_selected = (key == self.cannon.selected_bullet_type)
            
            # Highlight selected bullet
            if is_selected:
                pygame.draw.rect(self.screen, YELLOW, (menu_x - 5, y_pos - 2, 260, 22))
            
            # Bullet icon
            pygame.draw.circle(self.screen, bullet_data['color'], 
                             (menu_x + 10, y_pos + 10), 
                             min(bullet_data['radius'], 8))
            
            # Bullet name and weight
            name_text = f"{i+1}. {bullet_data['name']} ({bullet_data['weight']:.1f}x)"
            color = BLACK if not is_selected else RED
            text = self.small_font.render(name_text, True, color)
            self.screen.blit(text, (menu_x + 25, y_pos))
    
    def draw(self):
        self.draw_background()
        
        # Draw trajectory preview (optional - shows where the shot will go)
        if self.projectile is None or not self.projectile.active:
            preview_points = []
            # Calculate starting position at end of barrel
            rads = math.radians(self.cannon.angle)
            start_x = self.cannon.x + math.cos(rads) * self.cannon.barrel_length
            start_y = self.cannon.y - math.sin(rads) * self.cannon.barrel_length
            temp_proj = Projectile(start_x, start_y, self.cannon.power, self.cannon.angle, 
                                  self.cannon.selected_bullet_type)
            
            for _ in range(300):  # Preview 300 frames ahead
                temp_proj.update(self.wind)
                if temp_proj.y > SCREEN_HEIGHT - GROUND_HEIGHT or not temp_proj.active:
                    break
                preview_points.append((int(temp_proj.x), int(temp_proj.y)))
            
            # Draw preview trajectory
            for point in preview_points[::5]:  # Draw every 5th point for performance
                if 0 <= point[0] <= SCREEN_WIDTH and 0 <= point[1] <= SCREEN_HEIGHT:
                    pygame.draw.circle(self.screen, (200, 200, 200, 100), point, 2)
        
        # Draw target
        self.target.draw(self.screen)
        
        # Draw cannon
        self.cannon.draw(self.screen)
        
        # Draw projectile
        if self.projectile:
            self.projectile.draw(self.screen)
        
        # Draw UI
        self.draw_ui()
        
        pygame.display.flip()
    
    def run(self):
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        running = False
                    elif event.key == pygame.K_r:
                        # Reset game
                        self.target = Target(
                            random.randint(SCREEN_WIDTH // 2, SCREEN_WIDTH - 100),
                            random.randint(100, SCREEN_HEIGHT - GROUND_HEIGHT - 200),
                            35
                        )
                        self.projectile = None
                        self.shots = 0
                        self.hits = 0
                    elif event.key == pygame.K_w and pygame.key.get_mods() & pygame.KMOD_SHIFT:
                        # Random wind
                        self.wind = random.uniform(-0.1, 0.1)
                    elif event.key == pygame.K_q:
                        # Cycle bullet type backward
                        self.cannon.cycle_bullet_type(-1)
                    elif event.key == pygame.K_e:
                        # Cycle bullet type forward
                        self.cannon.cycle_bullet_type(1)
                    elif event.key == pygame.K_1:
                        self.cannon.select_bullet_type(BULLET_TYPE_KEYS[0] if len(BULLET_TYPE_KEYS) > 0 else 'human')
                    elif event.key == pygame.K_2:
                        self.cannon.select_bullet_type(BULLET_TYPE_KEYS[1] if len(BULLET_TYPE_KEYS) > 1 else 'human')
                    elif event.key == pygame.K_3:
                        self.cannon.select_bullet_type(BULLET_TYPE_KEYS[2] if len(BULLET_TYPE_KEYS) > 2 else 'human')
                    elif event.key == pygame.K_4:
                        self.cannon.select_bullet_type(BULLET_TYPE_KEYS[3] if len(BULLET_TYPE_KEYS) > 3 else 'human')
                    elif event.key == pygame.K_5:
                        self.cannon.select_bullet_type(BULLET_TYPE_KEYS[4] if len(BULLET_TYPE_KEYS) > 4 else 'human')
                    elif event.key == pygame.K_6:
                        self.cannon.select_bullet_type(BULLET_TYPE_KEYS[5] if len(BULLET_TYPE_KEYS) > 5 else 'human')
                    elif event.key == pygame.K_7:
                        self.cannon.select_bullet_type(BULLET_TYPE_KEYS[6] if len(BULLET_TYPE_KEYS) > 6 else 'human')
                    elif event.key == pygame.K_8:
                        self.cannon.select_bullet_type(BULLET_TYPE_KEYS[7] if len(BULLET_TYPE_KEYS) > 7 else 'human')
            
            self.handle_input()
            self.update()
            self.draw()
            
            self.clock.tick(FPS)
        
        pygame.quit()

if __name__ == "__main__":
    game = Game()
    game.run()

