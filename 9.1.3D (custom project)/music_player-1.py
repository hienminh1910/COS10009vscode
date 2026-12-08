import pygame
import sys
from pygame import mixer
from mutagen.mp3 import MP3

# Constants
WIN_WIDTH = 600
WIN_HEIGHT = 800

TOP_COLOR = (30, 177, 250)
BOTTOM_COLOR = (29, 77, 181)

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (150, 255, 150)
PANEL_COLOR = (20, 40, 90)

TRACK_START = 250
TRACK_HEIGHT = 24
PLAYER_TOP = 640

# Genre dictionary
GENRE = {
    "POP": 1,
    "CLASSIC": 2,
    "JAZZ": 3,
    "ROCK": 4
}


# Record definitions
class Track:
    def __init__(self, name, location):
        self.name = name
        self.location = location
        self.duration = MP3(location).info.length


class Album:
    def __init__(self, title, artist, artwork, tracks):
        self.title = title
        self.artist = artist
        self.artwork = artwork
        self.tracks = tracks

        image = pygame.image.load(artwork)
        self.image = pygame.transform.scale(image, (120, 120))


# Stores the current state of the music player
class Player:
    def __init__(self):
        self.albums = []
        self.selected_album = -1
        self.playing_album = -1
        self.playing_track = -1

        self.paused = False
        self.position = 0.0
        self.start_position = 0.0


# Initialization
def init():
    pygame.init()
    mixer.init()

    screen = pygame.display.set_mode(
    (WIN_WIDTH, WIN_HEIGHT),
    pygame.SCALED | pygame.FULLSCREEN
)
    pygame.display.set_caption("Music Player")

    return screen


# Read a single track
def read_track(music_file):
    name = music_file.readline().strip()
    location = music_file.readline().strip()

    return Track(name, location)


# Read all tracks in an album
def read_tracks(music_file):
    count = int(music_file.readline())
    tracks = []

    index = 0

    while index < count:
        track = read_track(music_file)
        tracks.append(track)
        index += 1

    return tracks


# Read a single album
def read_album(music_file):
    title = music_file.readline().strip()
    artist = music_file.readline().strip()
    artwork = music_file.readline().strip()
    tracks = read_tracks(music_file)

    return Album(title, artist, artwork, tracks)


# Load albums and tracks
def load_albums():
    music_file = open("albums.txt", "r", encoding="utf-8")

    count = int(music_file.readline())
    albums = []

    index = 0

    while index < count:
        album = read_album(music_file)
        albums.append(album)
        index += 1

    music_file.close()

    return albums


# Display text at a given position
def draw_text(screen, text, size, color, x, y):
    font = pygame.font.SysFont(None, size)
    image = font.render(text, True, color)

    screen.blit(image, (x, y))


# Display text in the center of a given area
def draw_centered_text(screen, text, size, color, x, y):
    font = pygame.font.SysFont(None, size)
    image = font.render(text, True, color)

    rectangle = image.get_rect(center=(x, y))
    screen.blit(image, rectangle)


# Draw the artwork on the screen for all albums
def draw_albums(screen, player):
    index = 0

    while index < len(player.albums):
        album = player.albums[index]

        x = 15 + index * 145
        y = 50

        # Highlight selected album
        if index == player.selected_album:
            pygame.draw.rect(
                screen,
                WHITE,
                (x - 4, y - 4, 128, 128),
                3
            )

        screen.blit(album.image, (x, y))

        # Display album title
        font = pygame.font.SysFont(None, 20)
        title = font.render(album.title, True, WHITE)

        if title.get_width() > 135:
            title = pygame.transform.scale(
                title, (135, title.get_height())
            )

        screen.blit(title, (x, y + 130))

        # Display artist
        draw_text(
            screen, album.artist, 20,
            WHITE, x, y + 150
        )

        index += 1


# Detects if a mouse sensitive area has been clicked
def area_clicked(leftX, topY, rightX, bottomY):
    mouse_x, mouse_y = pygame.mouse.get_pos()

    return (
        leftX <= mouse_x < rightX
        and topY <= mouse_y < bottomY
    )


# Display a single track
def display_track(screen, title, ypos):
    draw_text(screen, title, 22, BLACK, 45, ypos)


# Display tracks from the selected album
def draw_tracks(screen, player):
    if player.selected_album == -1:
        draw_text(
            screen,
            "Click an album to display its tracks",
            24, WHITE, 30, 250
        )
        return

    album = player.albums[player.selected_album]

    draw_text(
        screen,
        album.title + " - Tracks",
        24, WHITE, 30, 225
    )

    index = 0

    while index < len(album.tracks):
        ypos = TRACK_START + index * TRACK_HEIGHT

        if (
            player.selected_album == player.playing_album
            and index == player.playing_track
        ):
            color = GREEN
        else:
            color = (230, 240, 255)

        pygame.draw.rect(
            screen,
            color,
            (30, ypos, 540, 24),
            border_radius=3
        )

        track = album.tracks[index]

        title = str(index + 1) + ". " + track.name

        display_track(screen, title, ypos + 4)

        index += 1


# Return the currently playing track
def get_current_track(player):
    if player.playing_album == -1:
        return None

    album = player.albums[player.playing_album]

    return album.tracks[player.playing_track]


# Play a selected track
def play_track(track, album, player):
    song_location = player.albums[album].tracks[track].location

    mixer.music.stop()
    mixer.music.load(song_location)
    mixer.music.play()

    player.playing_album = album
    player.playing_track = track

    player.paused = False
    player.position = 0.0
    player.start_position = 0.0


# Pause or resume playback
def pause_resume(player):
    if player.playing_track == -1:
        return

    if player.paused:
        mixer.music.unpause()
        player.paused = False

    else:
        update_position(player)
        mixer.music.pause()
        player.paused = True


# Play the previous track
def previous_track(player):
    if player.playing_album == -1:
        return

    album = player.playing_album
    track = player.playing_track - 1

    if track < 0:
        track = len(player.albums[album].tracks) - 1

    play_track(track, album, player)


# Play the next track
def next_track(player):
    if player.playing_album == -1:
        return

    album = player.playing_album
    track = player.playing_track + 1

    if track >= len(player.albums[album].tracks):
        track = 0

    play_track(track, album, player)


# Update the current playback position
def update_position(player):
    if player.playing_track == -1 or player.paused:
        return

    elapsed = mixer.music.get_pos()

    if elapsed >= 0:
        player.position = (
            player.start_position + elapsed / 1000
        )

        track = get_current_track(player)

        if player.position > track.duration:
            player.position = track.duration


# Seek to a specific position in the song
def seek_track(player, position):
    track = get_current_track(player)

    if track is None:
        return

    # Prevent seeking outside the song
    if position < 0:
        position = 0

    if position >= track.duration:
        position = max(0, track.duration - 0.1)

    # Remember whether playback was paused
    was_paused = player.paused

    mixer.music.play(start=position)

    player.start_position = position
    player.position = position

    if was_paused:
        mixer.music.pause()

    player.paused = was_paused


# Go backward by five seconds
def backward_five(player):
    update_position(player)
    seek_track(player, player.position - 5)


# Go forward by five seconds
def forward_five(player):
    update_position(player)
    seek_track(player, player.position + 5)


# Convert seconds into minutes and seconds
def format_time(seconds):
    seconds = int(seconds)

    minutes = seconds // 60
    remaining_seconds = seconds % 60

    return f"{minutes}:{remaining_seconds:02d}"


# Draw a coloured background
def draw_background(screen):
    screen.fill(TOP_COLOR)

    pygame.draw.rect(
        screen,
        BOTTOM_COLOR,
        (0, 220, WIN_WIDTH, WIN_HEIGHT - 220)
    )


# Draw previous and next track icons
def draw_skip_button(screen, x, y, direction):
    if direction == "previous":
        pygame.draw.polygon(
            screen,
            WHITE,
            [(x + 10, y - 10),
             (x - 7, y),
             (x + 10, y + 10)]
        )

        pygame.draw.rect(
            screen, WHITE,
            (x - 11, y - 10, 4, 20)
        )

    else:
        pygame.draw.polygon(
            screen,
            WHITE,
            [(x - 10, y - 10),
             (x + 7, y),
             (x - 10, y + 10)]
        )

        pygame.draw.rect(
            screen, WHITE,
            (x + 7, y - 10, 4, 20)
        )


# Draw play or pause button
def draw_play_button(screen, player):
    pygame.draw.circle(
        screen, WHITE, (300, 765), 27
    )

    if player.paused or player.playing_track == -1:
        # Play triangle
        pygame.draw.polygon(
            screen,
            PANEL_COLOR,
            [(293, 753), (293, 777), (312, 765)]
        )

    else:
        # Pause bars
        pygame.draw.rect(
            screen, PANEL_COLOR,
            (291, 753, 6, 24)
        )

        pygame.draw.rect(
            screen, PANEL_COLOR,
            (303, 753, 6, 24)
        )


# Draw the playback progress bar
def draw_progress_bar(screen, player):
    track = get_current_track(player)

    bar_x = 30
    bar_y = 710
    bar_width = 540

    pygame.draw.rect(
        screen,
        (100, 120, 160),
        (bar_x, bar_y, bar_width, 6),
        border_radius=3
    )

    if track is not None:
        progress = player.position / track.duration

        progress = max(0, min(1, progress))

        progress_width = int(bar_width * progress)

        pygame.draw.rect(
            screen,
            GREEN,
            (bar_x, bar_y, progress_width, 6),
            border_radius=3
        )

        pygame.draw.circle(
            screen,
            WHITE,
            (bar_x + progress_width, bar_y + 3),
            6
        )

        elapsed = format_time(player.position)
        duration = format_time(track.duration)

    else:
        elapsed = "0:00"
        duration = "0:00"

    draw_text(screen, elapsed, 19, WHITE, 30, 721)

    draw_centered_text(
        screen, duration, 19, WHITE, 550, 729
    )


# Draw the music playback interface
def draw_now_playing(screen, player):
    pygame.draw.rect(
        screen,
        PANEL_COLOR,
        (0, PLAYER_TOP, WIN_WIDTH, WIN_HEIGHT - PLAYER_TOP)
    )

    track = get_current_track(player)

    if track is None:
        draw_text(
            screen,
            "No track playing",
            26, WHITE, 30, 665
        )

    else:
        album = player.albums[player.playing_album]

        # Small album artwork
        artwork = pygame.transform.scale(
            album.image, (50, 50)
        )

        screen.blit(artwork, (30, 650))

        # Song name
        draw_text(
            screen,
            track.name,
            25, WHITE, 95, 654
        )

        # Artist and album name
        draw_text(
            screen,
            album.artist + " - " + album.title,
            20, (190, 205, 230), 95, 680
        )

    draw_progress_bar(screen, player)

    # Previous track
    draw_skip_button(screen, 120, 765, "previous")

    # Backward five seconds
    draw_centered_text(
        screen, "-5s", 26, WHITE, 210, 765
    )

    # Play or pause
    draw_play_button(screen, player)

    # Forward five seconds
    draw_centered_text(
        screen, "+5s", 26, WHITE, 390, 765
    )

    # Next track
    draw_skip_button(screen, 480, 765, "next")


# Update
def update(player):
    if player.playing_track == -1:
        return

    if player.paused:
        return

    update_position(player)

    # Automatically play the next track
    if not mixer.music.get_busy():
        next_track(player)


# Draw album images, track list and playback controls
def draw(screen, player):
    draw_background(screen)

    draw_centered_text(
        screen, "Music Player", 36, WHITE, 300, 23
    )

    draw_albums(screen, player)
    draw_tracks(screen, player)
    draw_now_playing(screen, player)

    pygame.display.flip()


# Handle playback control clicks
def handle_player_click(player):
    # Click on progress bar
    if area_clicked(30, 700, 570, 720):
        track = get_current_track(player)

        if track is not None:
            mouse_x, mouse_y = pygame.mouse.get_pos()

            progress = (mouse_x - 30) / 540

            position = progress * track.duration

            seek_track(player, position)

    # Previous track
    elif area_clicked(95, 740, 145, 790):
        previous_track(player)

    # Backward five seconds
    elif area_clicked(185, 740, 235, 790):
        backward_five(player)

    # Play or pause
    elif area_clicked(273, 738, 327, 792):
        pause_resume(player)

    # Forward five seconds
    elif area_clicked(365, 740, 415, 790):
        forward_five(player)

    # Next track
    elif area_clicked(455, 740, 505, 790):
        next_track(player)


# Mouse Click Handling
def handle_mouse_click(player):
    mouse_x, mouse_y = pygame.mouse.get_pos()

    # Check playback controls first
    if mouse_y >= PLAYER_TOP:
        handle_player_click(player)
        return

    index = 0

    # Check whether an album was clicked
    while index < len(player.albums):
        x = 15 + index * 145
        y = 50

        if area_clicked(x, y, x + 135, y + 165):
            player.selected_album = index
            return

        index += 1

    # Check whether a track was clicked
    if player.selected_album != -1:
        album = player.albums[player.selected_album]

        index = 0

        while index < len(album.tracks):
            ypos = TRACK_START + index * TRACK_HEIGHT

            if area_clicked(30, ypos, 570, ypos + 24):
                play_track(
                    index,
                    player.selected_album,
                    player
                )
                return

            index += 1


def main():
    # Initialise
    screen = init()
    clock = pygame.time.Clock()

    player = Player()
    player.albums = load_albums()

    # Main Loop
    while True:
        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                mixer.music.stop()
                pygame.quit()
                sys.exit()

            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    handle_mouse_click(player)

        # Update Logic
        update(player)

        # Draw
        draw(screen, player)

        # Clock tick
        clock.tick(60)


if __name__ == "__main__":
    main()
