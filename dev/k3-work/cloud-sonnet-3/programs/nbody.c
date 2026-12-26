/* nbody.c (cloud-sonnet-3): the pair of nbody.lm2 */
#include <stdio.h>
#include <math.h>

typedef struct { double x, y, z, vx, vy, vz, mass; } body;

static void set(body *b, double x, double y, double z, double vx, double vy, double vz, double mass)
{
    b->x = x;
    b->y = y;
    b->z = z;
    b->vx = vx * 365.24;
    b->vy = vy * 365.24;
    b->vz = vz * 365.24;
    b->mass = mass * 39.47841760435743;
}

static void kick(body *a, body *b, double dt)
{
    double dx = a->x - b->x;
    double dy = a->y - b->y;
    double dz = a->z - b->z;
    double d2 = dx * dx + dy * dy + dz * dz;
    double mag = dt / (d2 * sqrt(d2));
    a->vx = a->vx - dx * b->mass * mag;
    a->vy = a->vy - dy * b->mass * mag;
    a->vz = a->vz - dz * b->mass * mag;
    b->vx = b->vx + dx * a->mass * mag;
    b->vy = b->vy + dy * a->mass * mag;
    b->vz = b->vz + dz * a->mass * mag;
}

static void move(body *b, double dt)
{
    b->x = b->x + dt * b->vx;
    b->y = b->y + dt * b->vy;
    b->z = b->z + dt * b->vz;
}

int main(void)
{
    static body bodies[5];
    set(&bodies[0], 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 1.0);
    set(&bodies[1], 4.84143144246472090230, -1.16032004402742838, -0.103622044471123109, 0.00166007664274403694, 0.00769901118419740425, -0.0000690460016972063023, 0.000954791938424326609);
    set(&bodies[2], 8.34336671824457987, 4.12479856412430479, -0.403523417114321381, -0.00276742510726862411, 0.00499852801234917238, 0.0000230417297573763929, 0.000285885980666130812);
    set(&bodies[3], 12.894369562139131, -15.111151401698631, -0.223307578892655734, 0.00296460137564761618, 0.00237847173959480950, -0.0000296589568540237562, 0.0000436624404335156298);
    set(&bodies[4], 15.3796971148509165, -25.9193146099879641, 0.179258772950371181, 0.00268067772490389322, 0.00162824170038242295, -0.0000951592254519715870, 0.0000515138902046611451);
    double px = 0.0, py = 0.0, pz = 0.0;
    for (size_t i = 0; i < 5; i++) {
        px += bodies[i].vx * bodies[i].mass;
        py += bodies[i].vy * bodies[i].mass;
        pz += bodies[i].vz * bodies[i].mass;
    }
    bodies[0].vx = 0.0 - px / 39.47841760435743;
    bodies[0].vy = 0.0 - py / 39.47841760435743;
    bodies[0].vz = 0.0 - pz / 39.47841760435743;
    for (int turn = 0; turn < 2; turn++) {
        double e = 0.0;
        for (size_t i = 0; i < 5; i++) {
            e = e + 0.5 * bodies[i].mass * (bodies[i].vx * bodies[i].vx + bodies[i].vy * bodies[i].vy + bodies[i].vz * bodies[i].vz);
            for (size_t j = i + 1; j < 5; j++) {
                double dx = bodies[i].x - bodies[j].x;
                double dy = bodies[i].y - bodies[j].y;
                double dz = bodies[i].z - bodies[j].z;
                e = e - bodies[i].mass * bodies[j].mass / sqrt(dx * dx + dy * dy + dz * dz);
            }
        }
        printf("%.9f\n", e);
        if (turn == 0) {
            for (int n = 0; n < 20000000; n++) {
                for (size_t i = 0; i < 5; i++)
                    for (size_t j = i + 1; j < 5; j++)
                        kick(&bodies[i], &bodies[j], 0.01);
                for (size_t i = 0; i < 5; i++)
                    move(&bodies[i], 0.01);
            }
        }
    }
    return 0;
}
