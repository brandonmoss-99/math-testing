import matplotlib.pyplot as plt
import math

##################
# Multiply 2 complex numbers, and display them and their result on the complex plane
# using polar form
##################

###############################################################################
# Can multiply the complex numbers using the angles and distance on the complex plane
c1 = complex(3, 4)
c2 = complex(3, 4)


# Calculate the angles φ (and convert to degrees)
# atan(o/a), where o is the imaginary value (opposite the angle to work out, height of triangle)
# and a is the real value (adjacent to angle to work out, the width of triangle)
angle_deg_c1 = math.atan(c1.imag/c1.real) * (180/math.pi)
angle_deg_c2 = math.atan(c2.imag/c2.real) * (180/math.pi)

# But more often we want it in radians
angle_rad_c1 = math.atan(c1.imag/c1.real)
angle_rad_c2 = math.atan(c2.imag/c2.real)


# Calculate the distances from the origin, using pythagoras c^2 = a^2 + b^2
dist_c1 = math.sqrt(c1.real ** 2 + c1.imag ** 2)
dist_c2 = math.sqrt(c2.real ** 2 + c2.imag ** 2)


# Represent polar form as a tuple, with magnitude/modulus (distance) and phase/argument (angle)
c1_p_deg = (dist_c1, angle_deg_c1)
c2_p_deg = (dist_c2, angle_deg_c2)
c1_p_rad = (dist_c1, angle_rad_c1)
c2_p_rad = (dist_c2, angle_rad_c2)


# Now we're in polar form, we can multiply complex numbers by multiplying the
# magnitude/modulus, and adding the phase/arguments
result_deg = (c1_p_deg[0] * c2_p_deg[0], c1_p_deg[1] + c2_p_deg[1])
result_rad = (c1_p_rad[0] * c2_p_rad[0], c1_p_rad[1] + c2_p_rad[1])


# Print outputs in degrees and radians
print(f"c1 - rect: {c1} -> pol (degrees): {c1_p_deg[0]}∠{c1_p_deg[1]}° pol (radians): {c1_p_rad[0]}e^{c1_p_rad[1]}i")
print(f"c2 - rect: {c2} -> pol (degrees): {c2_p_deg[0]}∠{c2_p_deg[1]}° pol (radians): {c2_p_rad[0]}e^{c2_p_rad[1]}i")
print(f"Result complex number -> pol (degrees): {result_deg[0]}∠{result_deg[1]}° pol (radians): {result_rad[0]}e^{result_rad[1]}i")

###############################################################################
# Plot the data
# Get other lengths of result line to plot
pos_x_result = math.cos(result_rad[1]) * result_rad[0]
pos_y_result = math.sin(result_rad[1]) * result_rad[0]

fig, ax = plt.subplots()
ax.set_xlabel('real plane')
ax.set_ylabel('imaginary plane')

ax.plot([0, c1.real], [0, c1.imag], 'x-', label=c1)
ax.plot([0, c2.real], [0, c2.imag], 'x-', label=c2)
ax.plot([0, pos_x_result], [0, pos_y_result], 'x--', label="result")

plt.xlim(-1 * max([abs(c1.real), abs(c2.real), abs(pos_x_result)]) - 1, max([abs(c1.real), abs(c2.real), abs(pos_x_result)]) + 1) # Set x-axis limits
plt.ylim(-1 * max([abs(c1.imag), abs(c2.imag), abs(pos_y_result)]) - 1, max([abs(c1.imag), abs(c2.imag), abs(pos_y_result)]) + 1) # Set y-axis limits
plt.grid(visible=True)
plt.legend(loc='best')
plt.show()
