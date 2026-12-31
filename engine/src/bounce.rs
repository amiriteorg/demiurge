//! A ball that falls on a floor and leaves it with a fixed share of its speed. State: height, speed (up is positive).

use crate::World;

pub struct Bounce {
    pub gravity: f64,
    /// Speed after an impact over speed before it.
    pub bounciness: f64,
    resting: bool,
}

/// Slower than this, m/s, a rebound is a rest: it would last less than a millionth of a second.
const REST: f64 = 5e-6;

impl Bounce {
    pub fn new(gravity: f64, bounciness: f64) -> Self {
        Bounce { gravity, bounciness, resting: false }
    }
}

impl World for Bounce {
    fn rate(&self, y: &[f64]) -> Vec<f64> {
        if self.resting { vec![0.0, 0.0] } else { vec![y[1], -self.gravity] }
    }

    /// One alarm: it touches the floor.
    fn alarms(&self, y: &[f64]) -> Vec<f64> {
        vec![if self.resting { 1.0 } else { y[0] }]
    }

    fn happen(&mut self, _: usize, y: &mut [f64]) {
        y[0] = 0.0;
        y[1] = -y[1] * self.bounciness;
        if y[1] < REST {
            y[1] = 0.0;
            self.resting = true;
        }
    }
}
