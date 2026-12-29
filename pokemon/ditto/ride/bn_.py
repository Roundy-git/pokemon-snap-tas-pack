BTN=[(0x8000,'A'),(0x4000,'B'),(0x2000,'Z'),(0x10,'R'),(8,'C_Up'),(4,'C_Down'),(2,'C_Left'),(1,'C_Right')]
def bn(b): return ' '.join(n for m,n in BTN if b&m)
