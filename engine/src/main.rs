//! `demiurge-engine rung0 STEP` prints the answers of rung 0 as lines of "name<tab>value".
//! The cases are in rungs/0-ruler/PREDICTION.md.

use demiurge_engine::{bounce::Bounce, pendulum::Pendulum, run, slide::Slide};

const G: f64 = 9.81;

fn main() {
    let args: Vec<String> = std::env::args().collect();
    match (args.get(1).map(String::as_str), args.get(2).and_then(|s| s.parse::<f64>().ok())) {
        (Some("rung0"), Some(dt)) if dt > 0.0 => rung0(dt),
        _ => {
            eprintln!("usage: demiurge-engine rung0 STEP_IN_SECONDS");
            std::process::exit(2);
        }
    }
}

fn rung0(dt: f64) {
    let (rod_m, rod_l, ball_m, ball_r, ball_at) = (0.05, 0.30, 0.2, 0.02, 0.25_f64);
    let inertia = rod_m * rod_l * rod_l / 3.0 + ball_m * (0.4 * ball_r * ball_r + ball_at * ball_at);
    let pull = G * (rod_m * rod_l / 2.0 + ball_m * ball_at);

    for deg in [10.0_f64, 90.0, 170.0] {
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
        if deg == 90.0 {
            println!("pendulum 90°: speed at the bottom, rad/s\t{fastest}");
        }
    }

    let start = 60.0_f64.to_radians();
    let mut stops = 0;
    run(&mut Pendulum::new(inertia, pull, 0.02, start), &mut vec![start, 0.0], dt, 10.0, &mut |m| {
        if m.alarm.is_some() {
            stops += 1;
            println!("pendulum with drag from 60°: turning point {stops}, °\t{}", m.y[0].abs().to_degrees());
        }
        stops < 3
    });

    run(&mut Slide::new(G, 0.0, 0.30, 1.0), &mut vec![0.0, 1.0], dt, 5.0, &mut |m| {
        if m.alarm.is_some() {
            println!("flat slide: distance, m\t{}\nflat slide: time, s\t{}", m.y[0], m.t);
        }
        m.alarm.is_none()
    });

    // The moment it passes 1 m lies between two steps; a straight line between them is close enough.
    let mut last = (0.0, 0.0, 0.0);
    run(&mut Slide::new(G, 30.0_f64.to_radians(), 0.25, 0.0), &mut vec![0.0, 0.0], dt, 5.0, &mut |m| {
        let now = (m.t, m.y[0], m.y[1]);
        if now.1 >= 1.0 {
            let part = (1.0 - last.1) / (now.1 - last.1);
            println!("30° slope: time for 1 m, s\t{}", last.0 + part * (now.0 - last.0));
            println!("30° slope: speed after 1 m, m/s\t{}", last.2 + part * (now.2 - last.2));
            return false;
        }
        last = now;
        true
    });

    let mut slid = vec![0.0, 0.0];
    run(&mut Slide::new(G, 10.0_f64.to_radians(), 0.30, 0.0), &mut slid, dt, 10.0, &mut |_| true);
    println!("extra: creep on a 10° slope in 10 s, mm\t{}", slid[0] * 1000.0);

    let (mut landings, mut height) = (0, 0.0_f64);
    run(&mut Bounce::new(G, 0.7), &mut vec![0.5, 0.0], dt, 5.0, &mut |m| {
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
