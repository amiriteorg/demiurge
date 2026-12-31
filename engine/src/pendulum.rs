//! Something heavy on a hinge, with dry friction in the hinge if wanted. State: angle from hanging down, speed.

use crate::World;

pub struct Pendulum {
    /// Moment of inertia about the hinge, kg·m².
    pub inertia: f64,
    /// Greatest turning force of gravity, when the arm is level, N·m.
    pub pull: f64,
    /// Dry friction in the hinge, N·m.
    pub drag: f64,
    /// +1 or -1 while it turns, 0 when the friction holds it.
    turning: f64,
}

impl Pendulum {
    pub fn new(inertia: f64, pull: f64, drag: f64, angle: f64) -> Self {
        let mut p = Pendulum { inertia, pull, drag, turning: 0.0 };
        p.let_go(angle);
        p
    }

    /// From rest it turns the way gravity pulls, unless the friction is stronger.
    fn let_go(&mut self, angle: f64) {
        let torque = -self.pull * angle.sin();
        self.turning = if torque.abs() <= self.drag { 0.0 } else { torque.signum() };
    }
}

impl World for Pendulum {
    fn rate(&self, y: &[f64]) -> Vec<f64> {
        if self.turning == 0.0 {
            return vec![0.0, 0.0];
        }
        vec![y[1], (-self.pull * y[0].sin() - self.drag * self.turning) / self.inertia]
    }

    /// One alarm: it stops.
    fn alarms(&self, y: &[f64]) -> Vec<f64> {
        vec![if self.turning == 0.0 { 1.0 } else { y[1] * self.turning }]
    }

    fn happen(&mut self, _: usize, y: &mut [f64]) {
        y[1] = 0.0;
        self.let_go(y[0]);
    }
}
