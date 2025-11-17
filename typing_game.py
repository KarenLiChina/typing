import pygame
import random
import sys

# 初始化pygame
pygame.init()

# 游戏窗口设置
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("打字游戏 - 设置版")

# 颜色定义
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
BLUE = (0, 120, 255)
YELLOW = (255, 255, 0)
RED = (255, 0, 0)
GRAY = (150, 150, 150)
LIGHT_BLUE = (100, 150, 255)

# 游戏参数
FPS = 60
DEFAULT_LETTERS = "ASDFGHJKL"
LETTER_SIZE = 36
BASE_SPEED = 0.05
SPEED_INCREMENT = 0.0005
MAX_LETTERS = 10
GAME_TIME = 60  # 每局90秒

# 字体
font = pygame.font.SysFont('simhei', LETTER_SIZE)
score_font = pygame.font.SysFont('simhei', 28)
title_font = pygame.font.SysFont('simhei', 40)

# 键盘映射
KEY_MAP = {
    pygame.K_a: 'A', pygame.K_b: 'B', pygame.K_c: 'C', pygame.K_d: 'D',
    pygame.K_e: 'E', pygame.K_f: 'F', pygame.K_g: 'G', pygame.K_h: 'H',
    pygame.K_i: 'I', pygame.K_j: 'J', pygame.K_k: 'K', pygame.K_l: 'L',
    pygame.K_m: 'M', pygame.K_n: 'N', pygame.K_o: 'O', pygame.K_p: 'P',
    pygame.K_q: 'Q', pygame.K_r: 'R', pygame.K_s: 'S', pygame.K_t: 'T',
    pygame.K_u: 'U', pygame.K_v: 'V', pygame.K_w: 'W', pygame.K_x: 'X',
    pygame.K_y: 'Y', pygame.K_z: 'Z'
}


class FallingLetter:
    def __init__(self, letter, speed_multiplier=1.0):
        self.letter = letter
        self.x = random.randint(50, WIDTH - 50)
        self.y = random.randint(-100, -40)
        self.speed = BASE_SPEED + random.uniform(0, 1)
        self.speed *= speed_multiplier
        self.color = (random.randint(100, 255), random.randint(100, 255), random.randint(100, 255))

    def update(self):
        self.y += self.speed
        return self.y > HEIGHT

    def draw(self):
        text = font.render(self.letter, True, self.color)
        screen.blit(text, (self.x, self.y))

    def check_match(self, key):
        return key == self.letter


class Button:
    def __init__(self, x, y, width, height, text, color=LIGHT_BLUE, hover_color=BLUE):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.color = color
        self.hover_color = hover_color
        self.is_hovered = False

    def draw(self, surface):
        color = self.hover_color if self.is_hovered else self.color
        pygame.draw.rect(surface, color, self.rect, border_radius=10)
        pygame.draw.rect(surface, WHITE, self.rect, 2, border_radius=10)

        text_surf = score_font.render(self.text, True, WHITE)
        text_rect = text_surf.get_rect(center=self.rect.center)
        surface.blit(text_surf, text_rect)

    def check_hover(self, pos):
        self.is_hovered = self.rect.collidepoint(pos)
        return self.is_hovered

    def is_clicked(self, pos, event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            return self.rect.collidepoint(pos)
        return False


class SettingsScreen:
    def __init__(self):
        self.letter_row1 = "QWERTYUIOP"
        self.letter_row2 = "ASDFGHJKL"
        self.letter_row3 = "ZXCVBNM"

        self.selected_letters = list(DEFAULT_LETTERS)
        self.speed_multiplier = 1.0
        self.letter_buttons = []
        self.speed_buttons = []
        self.start_button = Button(WIDTH // 2 - 100, HEIGHT - 80, 200, 50, "开始游戏")

        # 创建字母按钮
        button_size = 40
        margin = 10
        start_x = (WIDTH - (10 * (button_size + margin))) // 2

        for i, letter in enumerate(self.letter_row1):
            col = i % 10
            x = start_x + col * (button_size + margin)
            y = 100 + (button_size + margin)
            self.letter_buttons.append(Button(x, y, button_size, button_size, letter))
        for i, letter in enumerate(self.letter_row2):
            col = i % 10
            x = start_x + col * (button_size + margin) + 25
            y = 100 + 2 * (button_size + margin)
            self.letter_buttons.append(Button(x, y, button_size, button_size, letter))
        for i, letter in enumerate(self.letter_row3):
            col = i % 10
            x = start_x + col * (button_size + margin) + 50
            y = 100 + 3 * (button_size + margin)
            self.letter_buttons.append(Button(x, y, button_size, button_size, letter))
        # 创建速度按钮
        speeds = [0.2, 0.5, 1.0, 1.5]
        for i, speed in enumerate(speeds):
            x = WIDTH // 2 - 250 + i * 100
            y = 350
            self.speed_buttons.append(Button(x, y, 80, 40, f"{speed}x"))

    def handle_event(self, event):
        mouse_pos = pygame.mouse.get_pos()

        # 检查字母按钮
        for button in self.letter_buttons:
            button.check_hover(mouse_pos)
            if button.is_clicked(mouse_pos, event):
                letter = button.text
                if letter in self.selected_letters:
                    self.selected_letters.remove(letter)
                else:
                    self.selected_letters.append(letter)

        # 检查速度按钮
        for button in self.speed_buttons:
            button.check_hover(mouse_pos)
            if button.is_clicked(mouse_pos, event):
                self.speed_multiplier = float(button.text.replace('x', ''))

        # 检查开始按钮
        self.start_button.check_hover(mouse_pos)
        if self.start_button.is_clicked(mouse_pos, event):
            if len(self.selected_letters) > 0:
                return "start_game"

        return None

    def draw(self):
        screen.fill((0, 0, 30))  # 深蓝色背景

        # 标题
        title_text = title_font.render("打字游戏设置", True, YELLOW)
        screen.blit(title_text, (WIDTH // 2 - title_text.get_width() // 2, 50))

        # 选择字母提示
        letters_text = score_font.render("选择要练习的字母:", True, WHITE)
        screen.blit(letters_text, (WIDTH // 2 - letters_text.get_width() // 2, 110))

        # 绘制字母按钮
        for button in self.letter_buttons:
            # 如果字母被选中，改变颜色
            if button.text in self.selected_letters:
                original_color = button.color
                button.color = GREEN
                button.draw(screen)
                button.color = original_color
            else:
                button.draw(screen)

        # 速度设置
        speed_text = score_font.render("选择下落速度:", True, WHITE)
        screen.blit(speed_text, (WIDTH // 2 - speed_text.get_width() // 2, 310))

        # 绘制速度按钮
        for button in self.speed_buttons:
            # 如果速度被选中，改变颜色
            if button.text == f"{self.speed_multiplier}x":
                original_color = button.color
                button.color = GREEN
                button.draw(screen)
                button.color = original_color
            else:
                button.draw(screen)

        # 显示当前选择
        selected_text = score_font.render(f"已选择字母: {''.join(sorted(self.selected_letters))}", True, YELLOW)
        screen.blit(selected_text, (WIDTH // 2 - selected_text.get_width() // 2, 400))

        speed_display = score_font.render(f"当前速度: {self.speed_multiplier}x", True, YELLOW)
        screen.blit(speed_display, (WIDTH // 2 - speed_display.get_width() // 2, 430))

        # 提示
        if len(self.selected_letters) == 0:
            hint_text = score_font.render("请至少选择一个字母!", True, RED)
            screen.blit(hint_text, (WIDTH // 2 - hint_text.get_width() // 2, 470))

        # 绘制开始按钮
        self.start_button.draw(screen)


def main():
    clock = pygame.time.Clock()
    current_screen = "settings"  # 初始显示设置界面

    # 游戏变量
    falling_letters = []
    score = 0
    missed_letters = 0
    wrong_letters = 0
    game_over = False
    debug_info = "等待输入..."
    last_key_pressed = None

    # 计时器相关变量
    start_time = 0
    time_left = GAME_TIME

    # 设置
    settings = SettingsScreen()
    game_letters = DEFAULT_LETTERS
    speed_multiplier = 1.0

    # 用于防止重复检测
    key_states = {key: False for key in KEY_MAP.keys()}

    while True:
        mouse_pos = pygame.mouse.get_pos()

        # 处理事件
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if current_screen == "settings":
                result = settings.handle_event(event)
                if result == "start_game":
                    current_screen = "game"
                    game_letters = "".join(settings.selected_letters)
                    speed_multiplier = settings.speed_multiplier
                    # 重置游戏状态
                    falling_letters = []
                    score = 0
                    missed_letters = 0
                    wrong_letters = 0
                    game_over = False
                    start_time = pygame.time.get_ticks()
                    time_left = GAME_TIME

            elif current_screen == "game":
                if event.type == pygame.KEYDOWN and event.key == pygame.K_r and game_over:
                    # 返回设置界面
                    current_screen = "settings"

        if current_screen == "settings":
            settings.draw()

        elif current_screen == "game":
            if not game_over:
                # 更新计时器
                elapsed_time = (pygame.time.get_ticks() - start_time) // 1000
                time_left = max(0, GAME_TIME - elapsed_time)

                # 检查时间是否用完
                if time_left <= 0:
                    game_over = True
                    debug_info = "时间到!"

                # 持续检测键盘状态
                current_keys = pygame.key.get_pressed()

                # 检查每个字母键
                for key_code, letter in KEY_MAP.items():
                    if current_keys[key_code] and not key_states[key_code]:
                        # 键刚被按下
                        key_states[key_code] = True
                        last_key_pressed = letter
                        debug_info = f"检测到按键: {letter}"

                        # 检查匹配
                        matched = False
                        for falling_letter in falling_letters[:]:
                            if falling_letter.check_match(letter):
                                falling_letters.remove(falling_letter)
                                score += 1
                                matched = True
                                debug_info = f"消除 {letter}! 得分: {score}"
                                break

                        if not matched:
                            wrong_letters += 1
                            debug_info = f"错误字母数{wrong_letters}"

                    elif not current_keys[key_code] and key_states[key_code]:
                        # 键被释放
                        key_states[key_code] = False

                # 添加新字母
                if len(falling_letters) < MAX_LETTERS and random.random() < 0.05:
                    letter = random.choice(game_letters)
                    falling_letters.append(FallingLetter(letter, speed_multiplier))

                # 更新字母位置
                for letter in falling_letters[:]:
                    if letter.update():
                        missed_letters += 1
                        falling_letters.remove(letter)

            # 绘制游戏界面
            screen.fill((0, 0, 30))  # 深蓝色背景

            # 绘制字母
            for letter in falling_letters:
                letter.draw()

            # 绘制UI
            score_text = score_font.render(f"分数: {score}", True, GREEN)
            screen.blit(score_text, (20, 20))
            wrong_text = score_font.render(f"输入错误: {wrong_letters}", True, RED)
            screen.blit(wrong_text, (20, 50))
            missed_text = score_font.render(f"未输入字母: {missed_letters}", True, YELLOW)
            screen.blit(missed_text, (20, 80))

            # 显示计时器
            timer_text = score_font.render(f"剩余时间: {time_left}秒", True, WHITE)
            screen.blit(timer_text, (WIDTH - 200, 20))

            # speed_text = score_font.render(f"速度: {speed_multiplier:.1f}x", True, BLUE)
            # screen.blit(speed_text, (20, 110))
            #
            # debug_text = score_font.render(debug_info, True, YELLOW)
            # screen.blit(debug_text, (20, 140))

            # if last_key_pressed:
            #     last_key_text = score_font.render(f"最后按键: {last_key_pressed}", True, WHITE)
            #     screen.blit(last_key_text, (20, 170))
            #
            # current_letters = " ".join([l.letter for l in falling_letters])
            # letters_text = score_font.render(f"当前字母: {current_letters}", True, WHITE)
            # screen.blit(letters_text, (20, 200))
            #
            # # 显示练习的字母
            # practice_text = score_font.render(f"练习字母: {game_letters}", True, LIGHT_BLUE)
            # screen.blit(practice_text, (WIDTH - 250, 50))

            # 游戏结束画面
            if game_over:
                overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
                overlay.fill((0, 0, 0, 180))
                screen.blit(overlay, (0, 0))

                game_over_text = font.render("游戏结束!", True, RED)
                screen.blit(game_over_text, (WIDTH // 2 - game_over_text.get_width() // 2, HEIGHT // 2 - 50))

                final_score_text = score_font.render(f"最终分数: {score}", True, GREEN)
                screen.blit(final_score_text, (WIDTH // 2 - final_score_text.get_width() // 2, HEIGHT // 2))
                typing_spead = round(float(score / GAME_TIME), 2)
                final_score_text = score_font.render(f"输入速度: {typing_spead} 字/秒", True, GREEN)
                screen.blit(final_score_text, (WIDTH // 2 - final_score_text.get_width() // 2, HEIGHT // 2 + 50))

                restart_text = score_font.render("按 R 返回设置", True, WHITE)
                screen.blit(restart_text, (WIDTH // 2 - restart_text.get_width() // 2, HEIGHT // 2 + 100))

        pygame.display.flip()
        clock.tick(FPS)


if __name__ == "__main__":
    main()
