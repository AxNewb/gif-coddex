import imageio.v3 as iio
filenames = ['Downloads/nyan-cat1.png', 'Downloads/nyan-cat2.png' , 'Downloads/nyan-cat3.png']
images = [ ]

for filename in filenames:
  images.append(iio.imread(filename))

iio.imwrite('team.gif', images, duration = 500, loop = 0)