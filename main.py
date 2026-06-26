import os
import sys
import pygame

pygame.init()
try:
    pygame.mixer.init()
except pygame.error:
    print("Sound system could not start.")

# ==========================================================
# SPACE MISSION: ALIEN RIVER CROSSING
# 5 LEVELS + ENGLISH / MALAY / JAPANESE
# ==========================================================

WIDTH = 1000
HEIGHT = 650
FPS = 60
BOAT_CAPACITY = 2

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space Mission: Alien River Crossing")
clock = pygame.time.Clock()

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
IMAGE_DIR = os.path.join(BASE_DIR, "assets", "images")
SOUND_DIR = os.path.join(BASE_DIR, "assets", "sounds")

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
DARK = (20, 20, 35)
YELLOW = (255, 220, 80)
RED = (230, 70, 70)
GREEN = (80, 220, 120)
BLUE = (80, 200, 255)
ORANGE = (255, 160, 60)
PURPLE = (170, 100, 255)
GREY = (170, 170, 180)


def create_font(size, bold=False):
    font_names = [
        "meiryo", "yu gothic", "ms gothic",
        "noto sans cjk jp", "noto sans jp",
        "arial unicode ms", "arial", "dejavusans"
    ]
    font_path = pygame.font.match_font(font_names, bold=bold)
    if font_path:
        return pygame.font.Font(font_path, size)
    return pygame.font.SysFont("arial", size, bold=bold)


FONT = create_font(24)
SMALL = create_font(18)
TINY = create_font(15)
BIG = create_font(46, bold=True)

LANGUAGES = ["en", "ms", "ja"]
LANGUAGE_NAMES = {
    "en": "English",
    "ms": "Bahasa Melayu",
    "ja": "日本語",
}

TEXT = {
    "title": {"en": "SPACE MISSION", "ms": "MISI ANGKASA", "ja": "宇宙ミッション"},
    "subtitle": {"en": "Alien River Crossing", "ms": "Misi Menyeberangi Sungai Alien", "ja": "エイリアン川渡り"},
    "start": {"en": "Press ENTER to Start", "ms": "Tekan ENTER untuk Mula", "ja": "ENTERキーで開始"},
    "instructions": {"en": "Press I for Instructions", "ms": "Tekan I untuk Arahan", "ja": "Iキーで説明"},
    "quit": {"en": "Press ESC to Quit", "ms": "Tekan ESC untuk Keluar", "ja": "ESCキーで終了"},
    "language": {"en": "Press L to change language", "ms": "Tekan L untuk tukar bahasa", "ja": "Lキーで言語を変更"},
    "current_language": {"en": "Language: {language}", "ms": "Bahasa: {language}", "ja": "言語: {language}"},
    "music_note": {"en": "Music starts after ENTER", "ms": "Muzik bermula selepas ENTER", "ja": "音楽はENTER後に開始"},
    "instructions_title": {"en": "INSTRUCTIONS", "ms": "ARAHAN", "ja": "説明"},
    "scroll": {"en": "UP/DOWN or Mouse Wheel = Scroll | BACKSPACE = Menu | L = Language", "ms": "UP/DOWN atau roda tetikus = Skrol | BACKSPACE = Menu | L = Bahasa", "ja": "上下キー/マウスホイール = スクロール | BACKSPACE = メニュー | L = 言語"},
    "mission": {"en": "Mission:", "ms": "Misi:", "ja": "ミッション:"},
    "mission_text": {"en": "Move all characters from the LEFT BASE to the SAFE PLANET.", "ms": "Pindahkan semua watak dari PANGKALAN KIRI ke PLANET SELAMAT.", "ja": "全員を左の基地から安全な惑星へ移動させます。"},
    "controls": {"en": "Controls:", "ms": "Kawalan:", "ja": "操作:"},
    "rules": {"en": "Rules:", "ms": "Peraturan:", "ja": "ルール:"},
    "levels": {"en": "Levels:", "ms": "Tahap:", "ja": "レベル:"},
    "tips": {"en": "Tips:", "ms": "Tips:", "ja": "ヒント:"},
    "control_1": {"en": "1-5 = Select character/item", "ms": "1-5 = Pilih watak/item", "ja": "1〜5 = キャラクター/アイテムを選択"},
    "control_2": {"en": "SPACE = Move boat", "ms": "SPACE = Gerakkan bot", "ja": "SPACE = ボートを移動"},
    "control_3": {"en": "P = Pause | R = Restart current level | N = Next level", "ms": "P = Jeda | R = Mula semula tahap semasa | N = Tahap seterusnya", "ja": "P = 一時停止 | R = 現在のレベルを再開 | N = 次のレベル"},
    "control_4": {"en": "L = Change language | ESC = Quit", "ms": "L = Tukar bahasa | ESC = Keluar", "ja": "L = 言語変更 | ESC = 終了"},
    "rule_1": {"en": "The boat can carry maximum 2 passengers.", "ms": "Bot boleh membawa maksimum 2 penumpang.", "ja": "ボートは最大2人まで乗れます。"},
    "rule_2": {"en": "The level leader must be on the boat to move.", "ms": "Ketua tahap mesti berada di dalam bot untuk bergerak.", "ja": "そのレベルのリーダーが乗らないとボートは動きません。"},
    "rule_3": {"en": "Dangerous pairs cannot be left alone without the leader.", "ms": "Pasangan berbahaya tidak boleh ditinggalkan tanpa ketua.", "ja": "危険な組み合わせをリーダーなしで残せません。"},
    "level_text": {"en": "There are 5 levels. Higher levels have more characters, less time, different backgrounds, and more intense music.", "ms": "Terdapat 5 tahap. Tahap lebih tinggi mempunyai lebih banyak watak, masa lebih singkat, latar berbeza dan muzik lebih tegang.", "ja": "5つのレベルがあります。高いレベルほどキャラが増え、時間が短くなり、背景と音楽も激しくなります。"},
    "tip_text": {"en": "Plan every trip. Do not leave dangerous pairs alone.", "ms": "Rancang setiap perjalanan. Jangan tinggalkan pasangan berbahaya bersendirian.", "ja": "毎回の移動を計画し、危険な組み合わせを残さないでください。"},
    "left_base": {"en": "LEFT BASE", "ms": "PANGKALAN KIRI", "ja": "左基地"},
    "river": {"en": "SPACE RIVER", "ms": "SUNGAI ANGKASA", "ja": "宇宙の川"},
    "safe_planet": {"en": "SAFE PLANET", "ms": "PLANET SELAMAT", "ja": "安全な惑星"},
    "level": {"en": "Level", "ms": "Tahap", "ja": "レベル"},
    "time": {"en": "Time", "ms": "Masa", "ja": "時間"},
    "score": {"en": "Score", "ms": "Skor", "ja": "スコア"},
    "total_score": {"en": "Total Score", "ms": "Jumlah Skor", "ja": "合計スコア"},
    "select_bar": {"en": "1-{count} Select | SPACE Move | P Pause | R Restart | L Language", "ms": "1-{count} Pilih | SPACE Gerak | P Jeda | R Mula semula | L Bahasa", "ja": "1〜{count} 選択 | SPACE 移動 | P 一時停止 | R 再開 | L 言語"},
    "boat_rule": {"en": "Boat max: 2. Required leader: {captain}.", "ms": "Had bot: 2. Ketua wajib: {captain}.", "ja": "ボート最大: 2。必要なリーダー: {captain}。"},
    "lose_rule": {"en": "Lose: {a} + {b} without {captain}.", "ms": "Gagal: {a} + {b} tanpa {captain}.", "ja": "失敗: {captain}なしで{a} + {b}。"},
    "cannot_select": {"en": "Cannot select. Same side only. Boat max is 2.", "ms": "Tidak boleh pilih. Mesti di sisi yang sama. Bot maksimum 2.", "ja": "選択できません。同じ側のみ。ボートは最大2人です。"},
    "invalid_number": {"en": "This level only has {count} characters/items.", "ms": "Tahap ini hanya ada {count} watak/item.", "ja": "このレベルには{count}個のキャラ/アイテムしかありません。"},
    "captain_required": {"en": "{captain} must be on the boat to move.", "ms": "{captain} mesti berada di dalam bot untuk bergerak.", "ja": "ボートを動かすには{captain}が必要です。"},
    "time_over": {"en": "Time is over! Mission failed.", "ms": "Masa tamat! Misi gagal.", "ja": "時間切れ！ミッション失敗。"},
    "paused": {"en": "PAUSED", "ms": "DIJEDA", "ja": "一時停止"},
    "continue": {"en": "Press P to continue", "ms": "Tekan P untuk sambung", "ja": "Pキーで続行"},
    "failed": {"en": "MISSION FAILED", "ms": "MISI GAGAL", "ja": "ミッション失敗"},
    "success": {"en": "FINAL MISSION SUCCESS!", "ms": "MISI AKHIR BERJAYA!", "ja": "最終ミッション成功！"},
    "complete": {"en": "LEVEL {level} COMPLETE!", "ms": "TAHAP {level} SELESAI!", "ja": "レベル{level}クリア！"},
    "level_score": {"en": "Level Score: {score}", "ms": "Skor Tahap: {score}", "ja": "レベルスコア: {score}"},
    "next": {"en": "Press N for Next Level", "ms": "Tekan N untuk Tahap Seterusnya", "ja": "Nキーで次のレベル"},
    "restart_or_quit": {"en": "Press R to Restart or ESC to Quit", "ms": "Tekan R untuk Mula Semula atau ESC untuk Keluar", "ja": "Rキーで再開 / ESCキーで終了"},
    "restart_level": {"en": "Press R to Restart Current Level or ESC to Quit", "ms": "Tekan R untuk Mula Semula Tahap Ini atau ESC untuk Keluar", "ja": "Rキーで現在のレベル再開 / ESCキーで終了"},
}

# ==========================================================
# LEVEL DATA
# ==========================================================

LEVELS = [
    {
        "title": {"en": "Training Mission", "ms": "Misi Latihan", "ja": "訓練ミッション"},
        "time": 120,
        "captain": "captain",
        "background": "level1_background.png",
        "music": "level1_bgm.wav",
        "entities": [
            {"id": "captain", "names": {"en": "Captain", "ms": "Kapten", "ja": "隊長"}, "image": "captain.png", "colour": BLUE},
            {"id": "alien", "names": {"en": "Alien", "ms": "Alien", "ja": "エイリアン"}, "image": "alien.png", "colour": GREEN},
            {"id": "energy_crystal", "names": {"en": "Energy Crystal", "ms": "Kristal Tenaga", "ja": "エネルギークリスタル"}, "image": "energy_crystal.png", "colour": PURPLE},
        ],
        "lose_rules": [
            {"a": "alien", "b": "energy_crystal", "message": {"en": "Alien absorbed the Energy Crystal! Mission failed.", "ms": "Alien menyerap Kristal Tenaga! Misi gagal.", "ja": "エイリアンがエネルギークリスタルを吸収しました！ミッション失敗。"}},
        ],
    },
    {
        "title": {"en": "Toxic River Mission", "ms": "Misi Sungai Toksik", "ja": "毒の川ミッション"},
        "time": 105,
        "captain": "astronaut",
        "background": "level2_background.png",
        "music": "level2_bgm.wav",
        "entities": [
            {"id": "astronaut", "names": {"en": "Astronaut", "ms": "Angkasawan", "ja": "宇宙飛行士"}, "image": "astronaut.png", "colour": BLUE},
            {"id": "alien", "names": {"en": "Alien", "ms": "Alien", "ja": "エイリアン"}, "image": "alien.png", "colour": GREEN},
            {"id": "robot", "names": {"en": "Robot", "ms": "Robot", "ja": "ロボット"}, "image": "robot.png", "colour": GREY},
            {"id": "crystal", "names": {"en": "Crystal", "ms": "Kristal", "ja": "クリスタル"}, "image": "crystal.png", "colour": PURPLE},
        ],
        "lose_rules": [
            {"a": "alien", "b": "robot", "message": {"en": "Alien attacked the Robot! Mission failed.", "ms": "Alien menyerang Robot! Misi gagal.", "ja": "エイリアンがロボットを攻撃しました！ミッション失敗。"}},
            {"a": "robot", "b": "crystal", "message": {"en": "Robot stole the Crystal! Mission failed.", "ms": "Robot mencuri Kristal! Misi gagal.", "ja": "ロボットがクリスタルを盗みました！ミッション失敗。"}},
        ],
    },
    {
        "title": {"en": "Moon Base Escape", "ms": "Pelarian Pangkalan Bulan", "ja": "月面基地脱出"},
        "time": 90,
        "captain": "commander",
        "background": "level3_background.png",
        "music": "level3_bgm.wav",
        "entities": [
            {"id": "commander", "names": {"en": "Commander", "ms": "Komander", "ja": "司令官"}, "image": "commander.png", "colour": YELLOW},
            {"id": "space_beast", "names": {"en": "Space Beast", "ms": "Makhluk Angkasa", "ja": "宇宙獣"}, "image": "space_beast.png", "colour": RED},
            {"id": "engineer", "names": {"en": "Engineer", "ms": "Jurutera", "ja": "エンジニア"}, "image": "engineer.png", "colour": ORANGE},
            {"id": "fuel_cell", "names": {"en": "Fuel Cell", "ms": "Sel Bahan Api", "ja": "燃料セル"}, "image": "fuel_cell.png", "colour": BLUE},
        ],
        "lose_rules": [
            {"a": "space_beast", "b": "engineer", "message": {"en": "Space Beast attacked the Engineer! Mission failed.", "ms": "Makhluk Angkasa menyerang Jurutera! Misi gagal.", "ja": "宇宙獣がエンジニアを攻撃しました！ミッション失敗。"}},
            {"a": "engineer", "b": "fuel_cell", "message": {"en": "Engineer damaged the Fuel Cell! Mission failed.", "ms": "Jurutera merosakkan Sel Bahan Api! Misi gagal.", "ja": "エンジニアが燃料セルを壊しました！ミッション失敗。"}},
        ],
    },
    {
        "title": {"en": "Nebula Rescue", "ms": "Penyelamatan Nebula", "ja": "星雲レスキュー"},
        "time": 75,
        "captain": "pilot",
        "background": "level4_background.png",
        "music": "level4_bgm.wav",
        "entities": [
            {"id": "pilot", "names": {"en": "Pilot", "ms": "Juruterbang", "ja": "パイロット"}, "image": "pilot.png", "colour": BLUE},
            {"id": "void_monster", "names": {"en": "Void Monster", "ms": "Raksasa Void", "ja": "ボイドモンスター"}, "image": "void_monster.png", "colour": PURPLE},
            {"id": "scientist", "names": {"en": "Scientist", "ms": "Saintis", "ja": "科学者"}, "image": "scientist.png", "colour": BLUE},
            {"id": "plasma_core", "names": {"en": "Plasma Core", "ms": "Teras Plasma", "ja": "プラズマコア"}, "image": "plasma_core.png", "colour": RED},
            {"id": "supply_drone", "names": {"en": "Supply Drone", "ms": "Dron Bekalan", "ja": "補給ドローン"}, "image": "supply_drone.png", "colour": GREY},
        ],
        "lose_rules": [
            {"a": "void_monster", "b": "scientist", "message": {"en": "Void Monster attacked the Scientist! Mission failed.", "ms": "Raksasa Void menyerang Saintis! Misi gagal.", "ja": "ボイドモンスターが科学者を攻撃しました！ミッション失敗。"}},
            {"a": "scientist", "b": "plasma_core", "message": {"en": "Scientist overloaded the Plasma Core! Mission failed.", "ms": "Saintis menyebabkan Teras Plasma terlebih beban! Misi gagal.", "ja": "科学者がプラズマコアを過負荷にしました！ミッション失敗。"}},
        ],
    },
    {
        "title": {"en": "Final Galaxy Evacuation", "ms": "Pemindahan Akhir Galaksi", "ja": "最終銀河避難"},
        "time": 60,
        "captain": "galaxy_captain",
        "background": "level5_background.png",
        "music": "level5_bgm.wav",
        "entities": [
            {"id": "galaxy_captain", "names": {"en": "Galaxy Captain", "ms": "Kapten Galaksi", "ja": "銀河隊長"}, "image": "galaxy_captain.png", "colour": YELLOW},
            {"id": "shadow_alien", "names": {"en": "Shadow Alien", "ms": "Alien Bayang", "ja": "シャドウエイリアン"}, "image": "shadow_alien.png", "colour": PURPLE},
            {"id": "quantum_robot", "names": {"en": "Quantum Robot", "ms": "Robot Kuantum", "ja": "量子ロボット"}, "image": "quantum_robot.png", "colour": BLUE},
            {"id": "galaxy_core", "names": {"en": "Galaxy Core", "ms": "Teras Galaksi", "ja": "銀河コア"}, "image": "galaxy_core.png", "colour": PURPLE},
            {"id": "star_child", "names": {"en": "Star Child", "ms": "Anak Bintang", "ja": "星の子"}, "image": "star_child.png", "colour": YELLOW},
        ],
        "lose_rules": [
            {"a": "shadow_alien", "b": "quantum_robot", "message": {"en": "Shadow Alien corrupted the Quantum Robot! Mission failed.", "ms": "Alien Bayang merosakkan Robot Kuantum! Misi gagal.", "ja": "シャドウエイリアンが量子ロボットを汚染しました！ミッション失敗。"}},
            {"a": "quantum_robot", "b": "galaxy_core", "message": {"en": "Quantum Robot destabilized the Galaxy Core! Mission failed.", "ms": "Robot Kuantum mengganggu kestabilan Teras Galaksi! Misi gagal.", "ja": "量子ロボットが銀河コアを不安定にしました！ミッション失敗。"}},
        ],
    },
]


def tr(lang, key, **kwargs):
    text = TEXT[key].get(lang, TEXT[key]["en"])
    return text.format(**kwargs)


def draw_text(text, font, colour, x, y, center=False):
    image = font.render(str(text), True, colour)
    rect = image.get_rect()
    if center:
        rect.center = (x, y)
    else:
        rect.topleft = (x, y)
    screen.blit(image, rect)


def load_image(filename, size):
    path = os.path.join(IMAGE_DIR, filename)
    if os.path.exists(path):
        try:
            image = pygame.image.load(path).convert_alpha()
            return pygame.transform.scale(image, size)
        except pygame.error:
            return None
    return None


def load_sound(filename):
    path = os.path.join(SOUND_DIR, filename)
    if os.path.exists(path):
        try:
            return pygame.mixer.Sound(path)
        except pygame.error:
            return None
    return None


def play_music(filename, volume=0.58):
    path = os.path.join(SOUND_DIR, filename)
    if os.path.exists(path):
        try:
            pygame.mixer.music.load(path)
            pygame.mixer.music.set_volume(volume)
            pygame.mixer.music.play(-1)
        except pygame.error:
            print("Background music failed:", filename)
    else:
        print("Music file not found:", filename)


def stop_music():
    try:
        pygame.mixer.music.stop()
    except pygame.error:
        pass


class Entity:
    def __init__(self, data, left_pos, right_pos):
        self.id = data["id"]
        self.names = data["names"]
        self.colour = data["colour"]
        self.left_pos = left_pos
        self.right_pos = right_pos
        self.side = "left"
        self.x, self.y = left_pos
        self.radius = 30
        self.selected = False
        self.image = load_image(data["image"], (78, 78))

    def name(self, lang):
        return self.names.get(lang, self.names["en"])

    def target_position(self, boat):
        if self.side == "left":
            return self.left_pos
        if self.side == "right":
            return self.right_pos
        if self.side == "boat":
            index = boat.passengers.index(self) if self in boat.passengers else 0
            if index == 0:
                return boat.x - 38, boat.y - 18
            return boat.x + 38, boat.y - 18
        return self.x, self.y

    def update(self, boat):
        tx, ty = self.target_position(boat)
        self.x += (tx - self.x) * 0.18
        self.y += (ty - self.y) * 0.18

    def draw(self, lang):
        if self.image:
            rect = self.image.get_rect(center=(int(self.x), int(self.y)))
            screen.blit(self.image, rect)
        else:
            pygame.draw.circle(screen, self.colour, (int(self.x), int(self.y)), self.radius)
            pygame.draw.circle(screen, WHITE, (int(self.x), int(self.y)), self.radius, 3)

        if self.selected:
            pygame.draw.circle(screen, YELLOW, (int(self.x), int(self.y)), self.radius + 12, 3)

        draw_text(self.name(lang), TINY, WHITE, self.x, self.y + 47, center=True)


class Boat:
    def __init__(self):
        self.side = "left"
        self.x = 300
        self.y = 410
        self.target_x = 300
        self.passengers = []
        self.moving = False
        self.image = load_image("boat.png", (180, 95))

    def can_add(self, entity):
        return (not self.moving and entity.side == self.side and len(self.passengers) < BOAT_CAPACITY)

    def toggle_passenger(self, entity):
        if self.moving:
            return False

        if entity in self.passengers:
            self.passengers.remove(entity)
            entity.side = self.side
            return True

        if self.can_add(entity):
            self.passengers.append(entity)
            entity.side = "boat"
            return True

        return False

    def has_captain(self, captain_id):
        return any(entity.id == captain_id for entity in self.passengers)

    def start_move(self, captain_id):
        if self.moving:
            return False
        if not self.has_captain(captain_id):
            return False

        if self.side == "left":
            self.side = "right"
            self.target_x = 700
        else:
            self.side = "left"
            self.target_x = 300

        self.moving = True
        return True

    def update(self):
        if not self.moving:
            return False

        speed = 6
        if abs(self.x - self.target_x) <= speed:
            self.x = self.target_x
            self.moving = False
            return True

        if self.x < self.target_x:
            self.x += speed
        else:
            self.x -= speed

        return False

    def unload_all(self):
        for passenger in self.passengers:
            passenger.side = self.side
        self.passengers.clear()

    def draw(self):
        if self.image:
            rect = self.image.get_rect(center=(int(self.x), int(self.y)))
            screen.blit(self.image, rect)
        else:
            rect = pygame.Rect(self.x - 85, self.y - 35, 170, 70)
            pygame.draw.ellipse(screen, ORANGE, rect)
            pygame.draw.ellipse(screen, WHITE, rect, 3)
            draw_text("BOAT", SMALL, BLACK, self.x, self.y, center=True)


class GameManager:
    def __init__(self):
        self.state = "menu"
        self.lang = "en"
        self.current_level = 1
        self.level_data = LEVELS[0]
        self.boat = Boat()
        self.entities = []
        self.level_background = None
        self.lobby_background = load_image("lobby_background.png", (WIDTH, HEIGHT))
        self.start_time = pygame.time.get_ticks()
        self.remaining_time = self.level_data["time"]
        self.message = ""
        self.level_score = 0
        self.total_score = 0
        self.pause_start = 0
        self.instruction_scroll = 0

        self.move_sound = load_sound("move.wav")
        self.select_sound = load_sound("select.wav")
        self.start_sound = load_sound("start.wav")
        self.level_complete_sound = load_sound("level_complete.wav")
        self.win_sound = load_sound("win.wav")
        self.lose_sound = load_sound("lose.wav")
        self.error_sound = load_sound("error.wav")

    def t(self, key, **kwargs):
        return tr(self.lang, key, **kwargs)

    def level_title(self):
        return self.level_data["title"].get(self.lang, self.level_data["title"]["en"])

    def get_entity_name(self, entity_id):
        for data in self.level_data["entities"]:
            if data["id"] == entity_id:
                return data["names"].get(self.lang, data["names"]["en"])
        return entity_id

    def cycle_language(self):
        index = LANGUAGES.index(self.lang)
        self.lang = LANGUAGES[(index + 1) % len(LANGUAGES)]

    def get_y_positions(self, count):
        if count == 3:
            return [220, 355, 490]
        if count == 4:
            return [190, 300, 410, 520]
        return [160, 250, 340, 430, 520]

    def create_entities(self):
        entities = []
        y_positions = self.get_y_positions(len(self.level_data["entities"]))
        for index, data in enumerate(self.level_data["entities"]):
            y = y_positions[index]
            entities.append(Entity(data, (140, y), (860, y)))
        return entities

    def start_game(self):
        self.current_level = 1
        self.total_score = 0
        self.level_score = 0
        self.start_level()

    def start_level(self):
        self.state = "playing"
        self.level_data = LEVELS[self.current_level - 1]
        self.boat = Boat()
        self.entities = self.create_entities()
        self.level_background = load_image(self.level_data["background"], (WIDTH, HEIGHT))
        self.start_time = pygame.time.get_ticks()
        self.remaining_time = self.level_data["time"]
        self.message = ""
        self.level_score = 0

        if self.start_sound:
            self.start_sound.play()

        play_music(self.level_data["music"], volume=0.58)

    def restart_level(self):
        self.start_level()

    def next_level(self):
        if self.current_level < len(LEVELS):
            self.total_score += self.level_score
            self.current_level += 1
            self.level_score = 0
            self.start_level()

    def pause_game(self):
        if self.state == "playing":
            self.state = "paused"
            self.pause_start = pygame.time.get_ticks()
            try:
                pygame.mixer.music.pause()
            except pygame.error:
                pass
        elif self.state == "paused":
            pause_duration = pygame.time.get_ticks() - self.pause_start
            self.start_time += pause_duration
            self.state = "playing"
            try:
                pygame.mixer.music.unpause()
            except pygame.error:
                pass

    def get_instruction_lines(self):
        lines = [
            self.t("mission"), self.t("mission_text"), "",
            self.t("controls"), self.t("control_1"), self.t("control_2"), self.t("control_3"), self.t("control_4"), "",
            self.t("rules"), self.t("rule_1"), self.t("rule_2"), self.t("rule_3"), "",
            self.t("levels"),
        ]

        for index, level in enumerate(LEVELS, start=1):
            title = level["title"].get(self.lang, level["title"]["en"])
            count = len(level["entities"])
            time_limit = level["time"]
            if self.lang == "ms":
                lines.append(f"Tahap {index}: {title} - {count} watak, {time_limit} saat")
            elif self.lang == "ja":
                lines.append(f"レベル{index}: {title} - {count}個, {time_limit}秒")
            else:
                lines.append(f"Level {index}: {title} - {count} characters/items, {time_limit} seconds")

        lines.extend(["", self.t("level_text"), "", self.t("tips"), self.t("tip_text")])
        return lines

    def scroll_instructions(self, amount):
        lines = self.get_instruction_lines()
        content_height = len(lines) * 30
        visible_height = 420
        min_scroll = min(0, visible_height - content_height - 30)
        self.instruction_scroll += amount
        if self.instruction_scroll > 0:
            self.instruction_scroll = 0
        if self.instruction_scroll < min_scroll:
            self.instruction_scroll = min_scroll

    def get_side_ids(self, side):
        return [entity.id for entity in self.entities if entity.side == side]

    def select_entity(self, index):
        if self.state != "playing":
            return

        if index >= len(self.entities):
            self.message = self.t("invalid_number", count=len(self.entities))
            if self.error_sound:
                self.error_sound.play()
            return

        entity = self.entities[index]
        success = self.boat.toggle_passenger(entity)

        for item in self.entities:
            item.selected = False

        if success:
            entity.selected = True
            self.message = ""
            if self.select_sound:
                self.select_sound.play()
        else:
            self.message = self.t("cannot_select")
            if self.error_sound:
                self.error_sound.play()

    def move_boat(self):
        if self.state != "playing":
            return

        captain_id = self.level_data["captain"]
        if self.boat.start_move(captain_id):
            self.message = ""
            if self.move_sound:
                self.move_sound.play()
        else:
            captain_name = self.get_entity_name(captain_id)
            self.message = self.t("captain_required", captain=captain_name)
            if self.error_sound:
                self.error_sound.play()

    def update_timer(self):
        elapsed = (pygame.time.get_ticks() - self.start_time) // 1000
        self.remaining_time = self.level_data["time"] - elapsed
        if self.remaining_time <= 0:
            self.remaining_time = 0
            self.lose(self.t("time_over"))

    def check_rules(self):
        captain_id = self.level_data["captain"]
        for side in ["left", "right"]:
            ids = self.get_side_ids(side)
            if captain_id not in ids:
                for rule in self.level_data["lose_rules"]:
                    if rule["a"] in ids and rule["b"] in ids:
                        message = rule["message"].get(self.lang, rule["message"]["en"])
                        self.lose(message)
                        return

    def check_win(self):
        if all(entity.side == "right" for entity in self.entities):
            self.level_score = self.remaining_time * 10
            stop_music()
            if self.current_level < len(LEVELS):
                self.state = "level_complete"
                if self.level_complete_sound:
                    self.level_complete_sound.play()
            else:
                self.total_score += self.level_score
                self.state = "win"
                if self.win_sound:
                    self.win_sound.play()

    def lose(self, message):
        self.state = "lose"
        self.message = message
        stop_music()
        if self.lose_sound:
            self.lose_sound.play()

    def update(self):
        if self.state != "playing":
            return

        self.update_timer()
        arrived = self.boat.update()

        if arrived:
            self.boat.unload_all()
            self.check_rules()
            if self.state == "playing":
                self.check_win()

        for entity in self.entities:
            entity.update(self.boat)

    def draw_lobby_background(self):
        if self.lobby_background:
            screen.blit(self.lobby_background, (0, 0))
        else:
            fallback = load_image("level1_background.png", (WIDTH, HEIGHT))
            if fallback:
                screen.blit(fallback, (0, 0))
            else:
                screen.fill((18, 24, 50))

    def draw_game_background(self):
        if self.level_background:
            screen.blit(self.level_background, (0, 0))
        else:
            screen.fill((18, 24, 50))
            pygame.draw.rect(screen, (55, 90, 95), (0, 80, 300, HEIGHT - 80))
            pygame.draw.rect(screen, (65, 125, 85), (700, 80, 300, HEIGHT - 80))
            pygame.draw.rect(screen, (35, 110, 190), (300, 80, 400, HEIGHT - 80))

        pygame.draw.rect(screen, BLACK, (50, 88, 200, 35))
        pygame.draw.rect(screen, BLACK, (385, 88, 230, 35))
        pygame.draw.rect(screen, BLACK, (745, 88, 210, 35))
        draw_text(self.t("left_base"), SMALL, WHITE, 150, 105, center=True)
        draw_text(self.t("river"), SMALL, WHITE, 500, 105, center=True)
        draw_text(self.t("safe_planet"), SMALL, WHITE, 850, 105, center=True)

    def draw_hud(self):
        pygame.draw.rect(screen, DARK, (0, 0, WIDTH, 80))
        pygame.draw.line(screen, WHITE, (0, 80), (WIDTH, 80), 2)

        timer_colour = GREEN if self.remaining_time > 30 else RED
        draw_text(f"{self.t('level')}: {self.current_level}/{len(LEVELS)} - {self.level_title()}", SMALL, WHITE, 20, 12)
        draw_text(f"{self.t('time')}: {self.remaining_time}s", FONT, timer_colour, 20, 42)
        draw_text(f"{self.t('score')}: {self.total_score}", SMALL, YELLOW, 180, 47)
        draw_text(self.t("select_bar", count=len(self.entities)), SMALL, WHITE, 360, 18)
        draw_text(self.t("current_language", language=LANGUAGE_NAMES[self.lang]), SMALL, WHITE, 360, 45)

    def draw_rules(self):
        pygame.draw.rect(screen, DARK, (20, 555, 960, 80))
        pygame.draw.rect(screen, WHITE, (20, 555, 960, 80), 2)
        captain = self.get_entity_name(self.level_data["captain"])
        draw_text(self.t("boat_rule", captain=captain), TINY, WHITE, 35, 565)

        y = 588
        for rule in self.level_data["lose_rules"]:
            a = self.get_entity_name(rule["a"])
            b = self.get_entity_name(rule["b"])
            draw_text(self.t("lose_rule", a=a, b=b, captain=captain), TINY, YELLOW, 35, y)
            y += 21

    def draw_game(self):
        self.draw_game_background()
        self.draw_hud()
        self.boat.draw()

        for entity in self.entities:
            entity.draw(self.lang)

        self.draw_rules()

        if self.message:
            pygame.draw.rect(screen, BLACK, (150, 82, 700, 34), border_radius=10)
            draw_text(self.message, SMALL, RED, WIDTH // 2, 99, center=True)

    def draw_menu(self):
        self.draw_lobby_background()
        overlay = pygame.Surface((WIDTH, HEIGHT))
        overlay.set_alpha(115)
        overlay.fill(BLACK)
        screen.blit(overlay, (0, 0))

        draw_text(self.t("title"), BIG, BLUE, WIDTH // 2, 135, center=True)
        draw_text(self.t("subtitle"), BIG, YELLOW, WIDTH // 2, 195, center=True)
        draw_text(self.t("start"), FONT, WHITE, WIDTH // 2, 315, center=True)
        draw_text(self.t("instructions"), FONT, WHITE, WIDTH // 2, 360, center=True)
        draw_text(self.t("quit"), FONT, WHITE, WIDTH // 2, 405, center=True)
        draw_text(self.t("language"), SMALL, WHITE, WIDTH // 2, 485, center=True)
        draw_text(self.t("current_language", language=LANGUAGE_NAMES[self.lang]), SMALL, YELLOW, WIDTH // 2, 515, center=True)
        draw_text(self.t("music_note"), TINY, WHITE, WIDTH // 2, 550, center=True)

    def draw_instructions(self):
        self.draw_lobby_background()
        overlay = pygame.Surface((WIDTH, HEIGHT))
        overlay.set_alpha(175)
        overlay.fill(BLACK)
        screen.blit(overlay, (0, 0))

        draw_text(self.t("instructions_title"), BIG, YELLOW, WIDTH // 2, 70, center=True)
        draw_text(self.t("scroll"), TINY, WHITE, WIDTH // 2, 115, center=True)

        instruction_area = pygame.Rect(90, 145, 820, 420)
        pygame.draw.rect(screen, (15, 15, 30), instruction_area, border_radius=15)
        pygame.draw.rect(screen, WHITE, instruction_area, 2, border_radius=15)

        previous_clip = screen.get_clip()
        screen.set_clip(instruction_area)

        lines = self.get_instruction_lines()
        y = 165 + self.instruction_scroll
        headings = [self.t("mission"), self.t("controls"), self.t("rules"), self.t("levels"), self.t("tips")]

        for line in lines:
            colour = YELLOW if line in headings else WHITE
            draw_text(line, TINY, colour, 115, y)
            y += 30

        screen.set_clip(previous_clip)

        content_height = len(lines) * 30
        visible_height = 420
        if content_height > visible_height:
            bar_x = 925
            bar_y = 145
            bar_h = 420
            pygame.draw.rect(screen, WHITE, (bar_x, bar_y, 8, bar_h), 1)
            max_scroll = content_height - visible_height + 30
            scroll_ratio = -self.instruction_scroll / max_scroll
            scrollbar_y = bar_y + int(scroll_ratio * (bar_h - 60))
            pygame.draw.rect(screen, YELLOW, (bar_x, scrollbar_y, 8, 60))

    def draw_level_complete(self):
        self.draw_game()
        overlay = pygame.Surface((WIDTH, HEIGHT))
        overlay.set_alpha(185)
        overlay.fill(BLACK)
        screen.blit(overlay, (0, 0))

        draw_text(self.t("complete", level=self.current_level), BIG, GREEN, WIDTH // 2, HEIGHT // 2 - 100, center=True)
        draw_text(self.level_title(), FONT, YELLOW, WIDTH // 2, HEIGHT // 2 - 45, center=True)
        draw_text(self.t("level_score", score=self.level_score), FONT, WHITE, WIDTH // 2, HEIGHT // 2 + 5, center=True)
        draw_text(f"{self.t('total_score')}: {self.total_score + self.level_score}", FONT, YELLOW, WIDTH // 2, HEIGHT // 2 + 45, center=True)
        draw_text(self.t("next"), FONT, WHITE, WIDTH // 2, HEIGHT // 2 + 100, center=True)

    def draw_overlay(self, title, colour, subtitle, restart_current=False):
        self.draw_game()
        overlay = pygame.Surface((WIDTH, HEIGHT))
        overlay.set_alpha(185)
        overlay.fill(BLACK)
        screen.blit(overlay, (0, 0))

        draw_text(title, BIG, colour, WIDTH // 2, HEIGHT // 2 - 95, center=True)
        draw_text(subtitle, FONT, WHITE, WIDTH // 2, HEIGHT // 2 - 35, center=True)

        if self.state == "win":
            draw_text(f"{self.t('total_score')}: {self.total_score}", FONT, YELLOW, WIDTH // 2, HEIGHT // 2 + 10, center=True)

        bottom_text = self.t("restart_level") if restart_current else self.t("restart_or_quit")
        draw_text(bottom_text, FONT, WHITE, WIDTH // 2, HEIGHT // 2 + 75, center=True)

    def draw(self):
        if self.state == "menu":
            self.draw_menu()
        elif self.state == "instructions":
            self.draw_instructions()
        elif self.state == "playing":
            self.draw_game()
        elif self.state == "paused":
            self.draw_overlay(self.t("paused"), YELLOW, self.t("continue"), restart_current=True)
        elif self.state == "level_complete":
            self.draw_level_complete()
        elif self.state == "win":
            self.draw_overlay(self.t("success"), GREEN, self.level_title(), restart_current=False)
        elif self.state == "lose":
            self.draw_overlay(self.t("failed"), RED, self.message, restart_current=True)


def main():
    game = GameManager()
    running = True

    while running:
        clock.tick(FPS)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.MOUSEWHEEL and game.state == "instructions":
                game.scroll_instructions(event.y * 35)

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False

                elif event.key == pygame.K_l:
                    game.cycle_language()

                elif game.state == "menu":
                    if event.key == pygame.K_RETURN:
                        game.start_game()
                    elif event.key == pygame.K_i:
                        game.state = "instructions"
                        game.instruction_scroll = 0

                elif game.state == "instructions":
                    if event.key == pygame.K_BACKSPACE:
                        game.state = "menu"
                    elif event.key == pygame.K_DOWN:
                        game.scroll_instructions(-35)
                    elif event.key == pygame.K_UP:
                        game.scroll_instructions(35)

                elif game.state == "playing":
                    if event.key == pygame.K_1:
                        game.select_entity(0)
                    elif event.key == pygame.K_2:
                        game.select_entity(1)
                    elif event.key == pygame.K_3:
                        game.select_entity(2)
                    elif event.key == pygame.K_4:
                        game.select_entity(3)
                    elif event.key == pygame.K_5:
                        game.select_entity(4)
                    elif event.key == pygame.K_SPACE:
                        game.move_boat()
                    elif event.key == pygame.K_p:
                        game.pause_game()
                    elif event.key == pygame.K_r:
                        game.restart_level()

                elif game.state == "paused":
                    if event.key == pygame.K_p:
                        game.pause_game()
                    elif event.key == pygame.K_r:
                        game.restart_level()

                elif game.state == "level_complete":
                    if event.key == pygame.K_n:
                        game.next_level()
                    elif event.key == pygame.K_r:
                        game.restart_level()

                elif game.state == "lose":
                    if event.key == pygame.K_r:
                        game.restart_level()

                elif game.state == "win":
                    if event.key == pygame.K_r:
                        game.start_game()

        game.update()
        game.draw()
        pygame.display.flip()

    stop_music()
    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()