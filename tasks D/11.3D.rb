# Acknowledgement to the original authors of the code
# on which this example is based.

require 'gosu'

SCREEN_HEIGHT = 400
SCREEN_WIDTH = 400

class GameWindow < Gosu::Window
  def initialize
    super(SCREEN_WIDTH, SCREEN_HEIGHT)
    self.caption = "Gosu Example"

    @done = false
    @is_blue = true
    @x = 30
    @y = 30

    # Shape size
    @size = 60

    @time = Gosu
  end

  def update
    close if @done

    # Move left
    if button_down?(Gosu::KB_LEFT)
      @x -= 3
    end

    # Move right
    if button_down?(Gosu::KB_RIGHT)
      @x += 3
    end

    # Move up
    if button_down?(Gosu::KB_UP)
      @y -= 3
    end

    # Move down
    if button_down?(Gosu::KB_DOWN)
      @y += 3
    end

    # Prevent the shape from leaving the window
    @x = 0 if @x < 0
    @y = 0 if @y < 0

    @x = SCREEN_WIDTH - @size if @x > SCREEN_WIDTH - @size
    @y = SCREEN_HEIGHT - @size if @y > SCREEN_HEIGHT - @size

    puts "x is #{@x} y is #{@y} size is #{@size} timer is #{Gosu.milliseconds}"
  end

  def draw
    # Draw black background
    Gosu.draw_rect(
      0, 0,
      SCREEN_WIDTH, SCREEN_HEIGHT,
      Gosu::Color::BLACK
    )

    # Select shape colour
    if @is_blue
      color = Gosu::Color.rgb(0, 128, 255)
    else
      color = Gosu::Color.rgb(255, 100, 0)
    end

    # Draw shape
    Gosu.draw_rect(@x, @y, @size, @size, color)
  end

  def button_down(id)
    # Escape to close
    if id == Gosu::KB_ESCAPE
      @done = true
    end

    # Space to change colour
    if id == Gosu::KB_SPACE
      @is_blue = !@is_blue
    end

    # W to increase shape size
    if id == Gosu::KB_W
      @size += 10

      if @size > 120
        @size = 120
      end
    end

    # Q to decrease shape size
    if id == Gosu::KB_Q
      @size -= 10

      if @size < 0
        @size = 0
      end
    end

    # Keep the shape inside the window after resizing
    @x = 0 if @x < 0
    @y = 0 if @y < 0

    @x = SCREEN_WIDTH - @size if @x > SCREEN_WIDTH - @size
    @y = SCREEN_HEIGHT - @size if @y > SCREEN_HEIGHT - @size
  end
end

window = GameWindow.new
window.show
