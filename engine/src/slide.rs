//! A block on a straight slope, with dry friction. State: distance along the slope (down is positive), speed.

use crate::World;

pub struct Slide {
    /// Pull of gravity along the slope, m/s².
    along: f64,
    /// Friction as an acceleration, m/s².
    grip: f64,
    /// +1 or -1 while it slides, 0 when the friction holds it.
    sliding: f64,
}

impl Slide {
    pub fn new(gravity: f64, slope: f64, friction: f64, speed: f64) -> Self {
        let mut s = Slide { along: gravity * slope.sin(), grip: friction * gravity * slope.cos(), sliding: 0.0 };
        s.sliding = if speed != 0.0 { speed.signum() } else { s.when_let_go() };
        s
    }

    fn when_let_go(&self) -> f64 {
        if self.along.abs() <= self.grip { 0.0 } else { self.along.signum() }
    }
}

impl World for Slide {
    fn rate(&self, y: &[f64]) -> Vec<f64> {
        if self.sliding == 0.0 {
            return vec![0.0, 0.0];
        }
        vec![y[1], self.along - self.grip * self.sliding]
    }

    /// One alarm: it stops.
    fn alarms(&self, y: &[f64]) -> Vec<f64> {
        vec![if self.sliding == 0.0 { 1.0 } else { y[1] * self.sliding }]
    }

    fn happen(&mut self, _: usize, y: &mut [f64]) {
        y[1] = 0.0;
        self.sliding = self.when_let_go();
    }
}
