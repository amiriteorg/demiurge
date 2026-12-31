//! A small physics engine for one thing at a time.
//!
//! Between two happenings (an impact, a stop) motion is smooth, and the classic fourth-order Runge-Kutta method follows it
//! very closely. At a happening the rules change at once. So the engine does two things: follow the smooth part, and find
//! the moment of the next happening instead of stepping over it.

pub mod slide;
pub mod pendulum;
pub mod bounce;

/// One thing that moves. Its state is a short list of numbers, for example angle and speed.
pub trait World {
    /// How fast each number of the state changes.
    fn rate(&self, y: &[f64]) -> Vec<f64>;
    /// Numbers that are positive as long as nothing happens. When one reaches zero, something does.
    fn alarms(&self, y: &[f64]) -> Vec<f64>;
    /// Something happened: alarm number `which` reached zero. Change the state, the rules, or both.
    fn happen(&mut self, which: usize, y: &mut [f64]);
}

/// A moment worth noting down.
#[derive(Clone, Debug)]
pub struct Moment {
    pub t: f64,
    pub y: Vec<f64>,
    /// Which alarm rang, or `None` for an ordinary step.
    pub alarm: Option<usize>,
}

/// One Runge-Kutta step of length `h`.
fn step(w: &dyn World, y: &[f64], h: f64) -> Vec<f64> {
    let moved = |k: &[f64], s: f64| -> Vec<f64> { y.iter().zip(k).map(|(a, b)| a + s * b).collect() };
    let k1 = w.rate(y);
    let k2 = w.rate(&moved(&k1, h / 2.0));
    let k3 = w.rate(&moved(&k2, h / 2.0));
    let k4 = w.rate(&moved(&k3, h));
    (0..y.len()).map(|i| y[i] + h / 6.0 * (k1[i] + 2.0 * k2[i] + 2.0 * k3[i] + k4[i])).collect()
}

/// The first alarm that rings within `h`, and when: halve the interval until the moment is known to a rounding error.
fn first_alarm(w: &dyn World, y: &[f64], h: f64) -> Option<(usize, f64)> {
    let before = w.alarms(y);
    let after = w.alarms(&step(w, y, h));
    let mut first: Option<(usize, f64)> = None;
    for i in 0..before.len() {
        if after[i] > 0.0 {
            continue;
        }
        // An alarm that is already at zero (a ball that has just bounced) must first be seen above zero.
        let (mut low, mut high) = (0.0, h);
        if before[i] <= 0.0 {
            low = h / 2.0;
            while w.alarms(&step(w, y, low))[i] <= 0.0 && low > 1e-12 {
                high = low;
                low /= 2.0;
            }
        }
        for _ in 0..60 {
            let mid = (low + high) / 2.0;
            if w.alarms(&step(w, y, mid))[i] > 0.0 { low = mid } else { high = mid }
        }
        if first.is_none_or(|(_, t)| high < t) {
            first = Some((i, high));
        }
    }
    first
}

/// Run from `y` for `end` seconds in steps of `dt`. `see` is shown every step and every happening, and stops the run by
/// returning `false`.
pub fn run(w: &mut dyn World, y: &mut Vec<f64>, dt: f64, end: f64, see: &mut dyn FnMut(&Moment) -> bool) {
    let mut t = 0.0;
    if !see(&Moment { t, y: y.clone(), alarm: None }) {
        return;
    }
    while end - t > 1e-12 {
        let h = dt.min(end - t);
        let (h, alarm) = match first_alarm(w, y, h) {
            Some((i, when)) => (when, Some(i)),
            None => (h, None),
        };
        *y = step(w, y, h);
        t += h;
        if let Some(i) = alarm {
            w.happen(i, y);
        }
        if !see(&Moment { t, y: y.clone(), alarm }) {
            return;
        }
    }
}
