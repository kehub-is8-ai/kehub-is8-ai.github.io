"""Line drawings of parametric curves for the community website."""
from math import cos, sin, tau
from pathlib import Path


def svg(width, height, elements):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}">' + ''.join(elements) + '</svg>'


def line(points, colour, width=1):
    coordinates = ' '.join(f'{x:.1f},{y:.1f}' for x, y in points)
    return f'<polyline points="{coordinates}" fill="none" stroke="{colour}" stroke-width="{width}"/>'


def knot(t, twist):
    radius = 108 + 66 * cos(3*t) + 17 * cos(twist + 2*t)
    x, y = radius*cos(2*t), radius*sin(2*t)
    z = 72*sin(3*t) + 17*sin(twist + 2*t)
    return 292 + 1.41*x, 205 + 1.38*(.53*y - .85*z), .85*y + .53*z


def draw_assets(folder: Path):
    strands = []
    for i in range(48):
        phase = tau*i/48
        for j in range(72):
            points = [knot(tau*(j+k/4)/72, phase) for k in range(5)]
            depth = sum(p[2] for p in points)/len(points)
            light = min(1, max(0, (depth+170)/340))
            colour = tuple(int(a+(b-a)*light) for a,b in zip((40,100,86),(215,250,173)))
            strands.append((depth, line([p[:2] for p in points], 'rgb(%d,%d,%d)' % colour, .95)))
    (folder/'knot.svg').write_text(svg(560,410,[p for _,p in sorted(strands)]))
    for name, bg, ink in [('discussion','#dceade','#649a79'), ('sandpit','#e3e0f3','#8680a8')]:
        shapes = [f'<rect width="160" height="220" fill="{bg}"/>']
        for i in range(52):
            pts = []
            for j in range(110):
                t = j/109
                if name == 'discussion':
                    pts.append((-12+184*t, 6+i*4.05+23*sin(t*tau*1.1+i*.08)))
                else:
                    radius = 12+i*2.9
                    pts.append((80+radius*cos(t*tau), 128+.83*radius*sin(t*tau)+15*cos(3*t*tau+i*.055)))
            shapes.append(line(pts, ink, .9))
        (folder/(name+'.svg')).write_text(svg(160,220,shapes))

