import matplotlib.pyplot as plt
import math

##################
# Multiply 2 complex numbers, and display them and their result on the complex plane
# using rectangular form
##################

###############################################################################
# Can multiply the complex numbers using the angles and distance on the complex plane
c1 = complex(2, 1)
c2 = complex(1, 2)

# Calculate the angles φ (and convert to degrees)
# atan(o/a), where o is the imaginary value (opposite the angle to work out, height of triangle)
# and a is the real value (adjacent to angle to work out, the width of triangle)
angle_deg_c1 = math.atan(c1.imag/c1.real) * (180/math.pi)
angle_deg_c2 = math.atan(c2.imag/c2.real) * (180/math.pi)
angle_deg_result = angle_deg_c1 + angle_deg_c2

# Calculate the distances from the origin, using pythagoras c^2 = a^2 + b^2
sqr_dist_c1 = c1.real ** 2 + c1.imag ** 2
sqr_dist_c2 = c2.real ** 2 + c2.imag ** 2

# Because sqrt(x . y) is the same as sqrt(x) . sqrt(y), get better precision
# leaving dist_c1 and dist_c2 as their squares, and doing the sqrt after
# multiplying both squares together.
# The distance between origin to the result complex number is equal to the
# multiplication of the other 2 complex number distances
dist_result = math.sqrt(sqr_dist_c1 * sqr_dist_c2)

print(f"Angles - c1: {angle_deg_c1}, c2: {angle_deg_c2}, result: {angle_deg_result}")
print(f"Distances - c1: {math.sqrt(sqr_dist_c1)}, c2: {math.sqrt(sqr_dist_c2)}, result: {dist_result}")

###############################################################################
# Plot the data
# Get other lengths of result line to plot
pos_x_result = math.cos(angle_deg_result / (180/math.pi)) * dist_result
pos_y_result = math.sin(angle_deg_result / (180/math.pi)) * dist_result

fig, ax = plt.subplots()

ax.plot([0, c1.real], [0, c1.imag], 'x-', label=c1)
ax.plot([0, c2.real], [0, c2.imag], 'x-', label=c2)
ax.plot([0, pos_x_result], [0, pos_y_result], 'x--', label="result")

ax.set_xlabel('real plane')
ax.set_ylabel('imaginary plane')

plt.xlim(-1 * max([abs(c1.real), abs(c2.real), abs(pos_x_result)]) - 1, max([abs(c1.real), abs(c2.real), abs(pos_x_result)]) + 1) # Set x-axis limits
plt.ylim(-1 * max([abs(c1.imag), abs(c2.imag), abs(pos_y_result)]) - 1, max([abs(c1.imag), abs(c2.imag), abs(pos_y_result)]) + 1) # Set y-axis limits
plt.grid(visible=True)
plt.legend(loc='best')
plt.show()
