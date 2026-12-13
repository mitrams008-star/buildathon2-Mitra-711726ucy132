# 🎮 Cyber Shield: Data Defender

> **One sentence:** Control a firewall shield to catch safe green data packets while dodging malicious red malware threats before your system is breached.

**Tool:** Pygame • **Made by:** Mitra (711726ucy132) • **Event:** Buildathon 2

## 🕹️ How to play

| Key | Action |
|---|---|
| ← → | Move Cyber Shield left and right |
| SPACE | Start / restart game |

## ✨ Features
- **Dynamic Threat Scaling:** Falling speed increases automatically every 50 points to raise the challenge.
- **Dual Object Mechanics:** Collect green data packets (+10 points) while avoiding instant-fail red malware blocks.
- **Firewall Integrity System:** Tracks 3 system lives if safe packets slip past your defense.

## ▶️ How to run
```powershell
# Install the library this game needs
pip install -r requirements.txt

# Start the game (a window opens)
python game.py
```

## 📸 Screenshot
![screenshot](screenshot/screenshot.png.jpg)

## 🧠 What I learned
- Managing game states (`start`, `playing`, and `game_over`) inside a 60 FPS Pygame loop.
- Using `pygame.Rect` collision detection and `random.randint()` to respawn falling objects dynamically.

## 🚀 What I'd add next
- Power-up shields that temporarily block malware on contact.
- Sound effects and background synth music using `pygame.mixer`.

