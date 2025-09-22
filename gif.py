import imageio.v3 as iio


images = [
    iio.imread('/Users/evasophieettinger/Desktop/python projects/dino/dino1.png'),
    iio.imread('/Users/evasophieettinger/Desktop/python projects/dino/dino2.png'),
    iio.imread('/Users/evasophieettinger/Desktop/python projects/dino/dino3.png'),
    iio.imread('/Users/evasophieettinger/Desktop/python projects/dino/dino4.png')
]

iio.imwrite(
    '/Users/evasophieettinger/Desktop/dino.gif',
    images,
    duration=300,  
    loop=0,      
    plugin='pillow'  
)

print("✅ GIF created successfully on your Desktop!")
print("Open 'dino.gif' to see your animation")