import pygame
import sqlite3
import random
import sys

conn = sqlite3.connect("Random_Number.db")
cursor = conn.cursor()
cursor.execute("""
CREATE TABLE IF NOT EXISTS database (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    guessed INTEGER,
    answer INTEGER,
    result TEXT
)
""")
conn.commit()

def result(guessed, answer, result):
    cursor.execute(
        "INSERT INTO database (guessed, answer, result) VALUES (?, ?, ?)",
        (guessed, answer, result)
    )
    conn.commit()

def score():
    cursor.execute("SELECT COUNT(*) FROM database")
    total = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM database WHERE result='Win'")
    wins = cursor.fetchone()[0]

    loss = total - wins
    if total > 0:
        accuracy = (wins / total * 100)
    else :
        accuracy = 0

    return total, wins, loss, accuracy

pygame.init()
width, height = 600, 400
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Guess the Number")

font = pygame.font.Font(None, 35)
clock = pygame.time.Clock()

target = random.randint(0, 10)
user_input = ""
message = "Guess a number between 0 and 10"

running = True
while running:
    screen.fill((30, 30, 30))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RETURN:
                if user_input.isdigit():
                    guess = int(user_input)
                    if 0 <= guess <= 10:
                        if guess == target:
                            message = "Correct!"
                            result(guess, target, "Win")
                        else:
                            message = f"Wrong! Number was {target}"
                            result(guess, target, "Loss")

                        target = random.randint(0, 10)
                        user_input = ""
            elif event.key == pygame.K_BACKSPACE:
                user_input = user_input[:-1]
            else:
                if event.unicode.isdigit():
                    user_input += event.unicode

    total, wins, loss, accuracy = score()

    texts = [
        message,
        f"Your Guess: {user_input}",
        f"Games: {total}",
        f"Wins: {wins} | Loss: {loss}",
        f"Accuracy: {accuracy:.2f}%"
    ]

    for i, text in enumerate(texts):
        rendered = font.render(text, True, (255, 255, 255))
        screen.blit(rendered, (50, 40 + i * 50))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
conn.close()
sys.exit()