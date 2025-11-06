## Is three a lot? Pi, no. e, Maybe.
<img width="1323" height="852" alt="image" src="https://github.com/user-attachments/assets/9addaf33-c550-4102-86e1-7d771e35852d" />

<img width="482" height="592" alt="image" src="https://github.com/user-attachments/assets/31f7acda-8d9f-4bcb-99a5-5c4c9a487744" />

The flow of pi. 

# Pi Visualization - 13,689 Digits

An interactive, artistic visualization of the first 13,689 digits of Pi (π), creating beautiful patterns through mathematical connections.

## Overview

This project transforms the mathematical constant Pi into a visual art piece by connecting consecutive digits with flowing curved lines around a circle. Each digit (0-9) is assigned a unique color and position on the circle, creating an organic pattern that emerges from the seemingly random sequence of Pi's digits.

## Features

### Interactive Animation
- **Play/Pause Control**: Watch the visualization build progressively as Pi's digits are processed
- **Speed Control**: Adjust animation speed from 1-100 with a responsive slider
- **Reset**: Clear and restart the visualization at any time
- **Fast Draw**: Instantly render all 13,689 digits

### Visual Design
- **Flowing Lines**: Curved connections between consecutive digits create an organic, flowing appearance
- **Ocean & Forest Color Palette**: 
  - Turquoise, Cadet Blue, Ocean Blue for aquatic tones
  - Multiple greens from Golden to Hunter to Cadmium
  - Warm Hazel accents for earth tones
- **Dynamic Dots**: Animated dots appear when consecutive repeating digits are found
  - Dot size indicates repetition count
  - Colors based on repetition frequency
  - Special pulsing effects for longer sequences (like the famous six 9s)
- **Minimalist Interface**: Clean black background with no visible boundaries

### User Interface
- **Hamburger Menu**: Sleek slide-out sidebar containing all controls
- **Progress Tracking**: Real-time display of current digit and position
- **Visual Progress Bar**: Shows completion percentage
- **Glassmorphic Design**: Modern UI with blur effects and smooth transitions

## Color Mapping

Each digit is mapped to a nature-inspired color:
- `0` → Blue Green (Turquoise)
- `1` → Castleton Green (Dark Forest)
- `2` → Cadet Blue
- `3` → Hazel (Golden Brown)
- `4` → Golden Green
- `5` → Ocean Blue
- `6` → Pine Green
- `7` → Cadmium Green
- `8` → Hunter Green
- `9` → Sea Green

## Technical Details

### Architecture
- **Pure JavaScript**: No external dependencies required
- **HTML5 Canvas**: Hardware-accelerated rendering
- **Responsive Design**: Adapts to different screen sizes
- **Performance Optimized**: Efficient batch processing for smooth animation

### Mathematical Elements
- **13,689 Digits**: Extensive sequence for complex patterns
- **Circular Mapping**: Each digit section occupies 36° of the circle
- **Bezier Curves**: Smooth quadratic curves connect digit positions
- **Sequential Positioning**: Lines accumulate to form the circle boundary

### Special Features
- **Repeating Digit Detection**: Identifies and highlights consecutive identical digits
- **Gradient Transitions**: Color gradients along connecting lines
- **Transparency Effects**: Subtle fading for depth perception
- **No Visible Boundaries**: Lines naturally define the circle's edge

## How to Use

1. **Open the Visualization**: Simply open `pi_visualization.html` in a modern web browser
2. **Access Controls**: Click the hamburger menu (☰) in the top-left corner
3. **Start Animation**: Click the Play button to begin the sequential drawing
4. **Adjust Speed**: Use the slider to control animation speed
5. **Quick View**: Click "Draw All" for instant full visualization

## Files

- `pi_visualization.html` - Main visualization file with all code embedded
- `pi_13689_digits.txt` - Raw text file containing Pi digits
- `pi_digits.js` - JavaScript file with Pi digits as a variable (if needed for other projects)
- `README.md` - This documentation file
- `LICENSE` - MIT License file

## Browser Compatibility

Works best in modern browsers with HTML5 Canvas support:
- Chrome/Edge 90+
- Firefox 88+
- Safari 14+
- Opera 76+

## Inspiration

This visualization explores the hidden patterns within Pi's seemingly random digits, transforming pure mathematics into visual art. The organic flow of lines creates a mandala-like pattern that emerges from the mathematical chaos, suggesting order within randomness.

## Interesting Facts

- The visualization includes the famous Feynman point - six consecutive 9s starting at position 762
- Each complete visualization contains 13,688 connecting lines
- The pattern is unique to Pi - different constants would create entirely different patterns
- Despite Pi's infinite and non-repeating nature, visual patterns emerge from the connections

## Future Enhancements

Potential additions could include:
- Sound synthesis based on digit sequences
- 3D visualization options
- Different mathematical constants (e, φ, √2)
- Export functionality for high-resolution images
- Statistical analysis overlay
- VR/AR viewing modes

## License

This project is open for educational and artistic purposes. Feel free to modify and share while providing attribution.

## Credits

Created as an artistic exploration of mathematical beauty, inspired by the infinite complexity and elegance of Pi.

Inspired from the blog and artwork of [Martin Kryzwinski](https://mk.bcgsc.ca/pi/art/circular-art/#l1home)

---

*"The universe is written in the language of mathematics."* - Galileo Galilei