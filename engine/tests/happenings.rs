//! What must come out when something happens between two steps. Every answer here has a formula of its own.

use demiurge_engine::{bounce::Bounce, pendulum::Pendulum, run, slide::Slide};

const G: f64 = 9.81;

fn near(got: f64, want: f64, by: f64) {
    assert!((got - want).abs() <= by, "got {got}, wanted {want}");
}

/// A bouncing ball lands endlessly often, ever faster, and is still at rest after a known time.
#[test]
fn endless_bounces_come_to_rest() {
    let (height, e) = (0.5_f64, 0.7);
    let fall = (2.0 * height / G).sqrt();
    let mut y = vec![height, 0.0];
    let mut last = 0.0;
    run(&mut Bounce::new(G, e), &mut y, 0.001, 5.0, &mut |m| {
        if m.alarm.is_some() {
            last = m.t;
        }
        true
    });
    near(last, fall * (1.0 + e) / (1.0 - e), 1e-5);
    assert_eq!(y, vec![0.0, 0.0]);
}

/// Pushed up a slope it stops. Then it stays if the friction holds it, and comes back slower if not.
#[test]
fn pushed_uphill() {
    let slope = 20.0_f64.to_radians();
    let up = |mu: f64| 1.0 / (2.0 * G * (slope.sin() + mu * slope.cos()));

    let mut y = vec![0.0, -1.0];
    run(&mut Slide::new(G, slope, 0.5, -1.0), &mut y, 0.001, 3.0, &mut |_| true);
    near(y[0], -up(0.5), 1e-9);
    assert_eq!(y[1], 0.0);

    let mut back = 0.0;
    run(&mut Slide::new(G, slope, 0.1, -1.0), &mut vec![0.0, -1.0], 0.001, 3.0, &mut |m| {
        back = m.y[1];
        m.y[0] <= 0.0
    });
    near(back, (2.0 * G * (slope.sin() - 0.1 * slope.cos()) * up(0.1)).sqrt(), 0.01);
}

/// Without friction a pendulum keeps its energy. With a stiff hinge it never starts.
#[test]
fn pendulum_keeps_its_energy_or_stays() {
    let (inertia, pull) = (0.0141, 0.564);
    let energy = |y: &[f64]| inertia * y[1] * y[1] / 2.0 - pull * y[0].cos();
    let mut y = vec![2.0, 0.0];
    let before = energy(&y);
    run(&mut Pendulum::new(inertia, pull, 0.0, 2.0), &mut y, 0.001, 60.0, &mut |_| true);
    near(energy(&y), before, 1e-6);

    let mut y = vec![0.3, 0.0];
    run(&mut Pendulum::new(inertia, pull, 0.2, 0.3), &mut y, 0.001, 1.0, &mut |_| true);
    assert_eq!(y, vec![0.3, 0.0]);
}

/// The moment of an impact must not depend on where the steps happen to fall.
#[test]
fn impact_between_two_steps() {
    for dt in [0.1, 0.03, 0.007] {
        let mut landed = 0.0;
        run(&mut Bounce::new(G, 0.7), &mut vec![0.5, 0.0], dt, 5.0, &mut |m| {
            landed = m.t;
            m.alarm.is_none()
        });
        near(landed, (2.0 * 0.5 / G).sqrt(), 1e-9);
    }
}
