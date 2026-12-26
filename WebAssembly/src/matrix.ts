// Row-major matrices stored in linear memory.
export function multiply(a: i32, b: i32, c: i32, n: i32): void {
  for (let i: i32 = 0; i < n; i++) {
    for (let j: i32 = 0; j < n; j++) {
      let sum: f64 = 0.0;
      for (let k: i32 = 0; k < n; k++) {
        sum += load<f64>(a + ((i*n+k)<<3)) * load<f64>(b + ((k*n+j)<<3));
      }
      store<f64>(c + ((i*n+j)<<3), sum);
    }
  }
}
