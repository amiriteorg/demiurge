//! `demiurge-engine rung0 ROUND STEP` prints the answers of rung 0 as lines of "name<tab>value".
//! The cases are in rungs/0-ruler/PREDICTION.md, PREDICTION-2.md and so on.

use demiurge_engine::{bounce::Bounce, pendulum::Pendulum, run, slide::Slide};

const G: f64 = 9.81;

/// Lengths in m, masses in kg, angles in degrees, speeds in m/s.
struct Case {
    rod: (f64, f64),
    /// Mass, radius, distance from the hinge.
    ball: (f64, f64, f64),
    swings: [f64; 3],
    fast: f64,
    /// Friction in the hinge in N·m, and the angle it starts from.
    drag: (f64, f64),
    /// First speed, friction.
    flat: (f64, f64),
    /// Angle, friction, length.
    slope: (f64, f64, f64),
    /// Angle, friction.
    hold: (f64, f64),
    /// Height, speed after an impact over speed before it.
    drop: (f64, f64),
}

const ROUNDS: [Case; 3] = [
    Case {
        rod: (0.05, 0.30),
        ball: (0.2, 0.02, 0.25),
        swings: [10.0, 90.0, 170.0],
        fast: 90.0,
        drag: (0.02, 60.0),
        flat: (1.0, 0.30),
        slope: (30.0, 0.25, 1.0),
        hold: (10.0, 0.30),
        drop: (0.5, 0.7),
    },
    Case {
        rod: (0.08, 0.40),
        ball: (0.35, 0.025, 0.33),
        swings: [45.0, 120.0, 160.0],
        fast: 120.0,
        drag: (0.06, 75.0),
        flat: (1.6, 0.22),
        slope: (25.0, 0.35, 0.7),
        hold: (15.0, 0.35),
        drop: (0.8, 0.6),
    },
    Case {
        rod: (0.12, 0.35),
        ball: (0.15, 0.03, 0.30),
        swings: [30.0, 100.0, 150.0],
        fast: 100.0,
        drag: (0.03, 80.0),
        flat: (1.3, 0.26),
        slope: (28.0, 0.22, 0.9),
        hold: (12.0, 0.25),
        drop: (0.4, 0.75),
    },
];

fn main() {
    let args: Vec<String> = std::env::args().collect();
    let case = args.get(2).and_then(|s| s.parse::<usize>().ok()).and_then(|n| ROUNDS.get(n.wrapping_sub(1)));
    let step = args.get(3).and_then(|s| s.parse::<f64>().ok()).filter(|dt| *dt > 0.0);
    match (args.get(1).map(String::as_str), case, step) {
        (Some("rung0"), Some(c), Some(dt)) => rung0(c, dt),
        _ => {
            eprintln!("usage: demiurge-engine rung0 ROUND STEP_IN_SECONDS");
            std::process::exit(2);
        }
    }
}

fn rung0(c: &Case, dt: f64) {
    let ((rod_m, rod_l), (ball_m, ball_r, ball_at)) = (c.rod, c.ball);
    let inertia = rod_m * rod_l * rod_l / 3.0 + ball_m * (0.4 * ball_r * ball_r + ball_at * ball_at);
    let pull = G * (rod_m * rod_l / 2.0 + ball_m * ball_at);

    for deg in c.swings {
        // Let go at rest, it is back after two stops.
        let start = deg.to_radians();
        let (mut stops, mut back, mut fastest) = (0, 0.0, 0.0_f64);
        run(&mut Pendulum::new(inertia, pull, 0.0, start), &mut vec![start, 0.0], dt, 10.0, &mut |m| {
            fastest = fastest.max(m.y[1].abs());
            if m.alarm.is_some() {
                stops += 1;
                back = m.t;
            }
            stops < 2
        });
        println!("pendulum {deg}°: period, s\t{back}");
        if deg == c.fast {
            println!("pendulum {deg}°: speed at the bottom, rad/s\t{fastest}");
        }
    }

    let (drag, from) = c.drag;
    let start = from.to_radians();
    let mut stops = 0;
    run(&mut Pendulum::new(inertia, pull, drag, start), &mut vec![start, 0.0], dt, 10.0, &mut |m| {
        if m.alarm.is_some() {
            stops += 1;
            println!("pendulum with drag from {from}°: turning point {stops}, °\t{}", m.y[0].abs().to_degrees());
        }
        stops < 3
    });

    let (speed, mu) = c.flat;
    run(&mut Slide::new(G, 0.0, mu, speed), &mut vec![0.0, speed], dt, 5.0, &mut |m| {
        if m.alarm.is_some() {
            println!("flat slide: distance, m\t{}\nflat slide: time, s\t{}", m.y[0], m.t);
        }
        m.alarm.is_none()
    });

    // The moment it reaches the end lies between two steps; a straight line between them is close enough.
    let (deg, mu, length) = c.slope;
    let mut last = (0.0, 0.0, 0.0);
    run(&mut Slide::new(G, deg.to_radians(), mu, 0.0), &mut vec![0.0, 0.0], dt, 5.0, &mut |m| {
        let now = (m.t, m.y[0], m.y[1]);
        if now.1 >= length {
            let part = (length - last.1) / (now.1 - last.1);
            println!("{deg}° slope: time for {length} m, s\t{}", last.0 + part * (now.0 - last.0));
            println!("{deg}° slope: speed after {length} m, m/s\t{}", last.2 + part * (now.2 - last.2));
            return false;
        }
        last = now;
        true
    });

    let (deg, mu) = c.hold;
    let mut slid = vec![0.0, 0.0];
    run(&mut Slide::new(G, deg.to_radians(), mu, 0.0), &mut slid, dt, 10.0, &mut |_| true);
    println!("extra: creep in 10 s, mm\t{}", slid[0] * 1000.0);

    let (drop, bounciness) = c.drop;
    let (mut landings, mut height) = (0, 0.0_f64);
    run(&mut Bounce::new(G, bounciness), &mut vec![drop, 0.0], dt, 5.0, &mut |m| {
        if m.alarm.is_some() {
            if landings > 0 {
                println!("bounce {landings}: height afterwards, m\t{height}");
            }
            landings += 1;
            height = 0.0;
            if landings <= 3 {
                println!("bounce {landings}: moment it lands, s\t{}", m.t);
            }
        }
        height = height.max(m.y[0]);
        landings < 4
    });
}
