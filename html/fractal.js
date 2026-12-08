/*! LMX | (c) 2026 Mikhail Kravchenko | https://michael0xf.github.io/LMX/ | MIT License */
// Mandelbrot background from the LastContact homepage.
(() => {
  const canvas = document.querySelector("[data-fractal-background]");
  const gl = canvas.getContext("webgl", {
    alpha: true,
    antialias: false,
    preserveDrawingBuffer: false
  });
  const REFERENCE_ORBIT_LENGTH = 512;
  const PIXELS_PER_VISIBLE_CHARACTER = 128;
  const MIN_RENDER_PIXELS = 60000;
  const MAX_RENDER_PIXELS = 560000;
  const SCROLL_IDLE_DELAY = 300;
  const START_CENTER = { real: -0.62, imaginary: 0 };
  const TARGET_CENTER = {
    real: -0.743643887037151,
    imaginary: 0.13182590420533
  };
  let animationFrame = 0;
  let scrollIdleTimer = 0;

  if (!gl) {
    canvas.style.background = "#050f26";
    return;
  }

  const floatTextures = gl.getExtension("OES_texture_float");
  const fragmentPrecision = gl.getShaderPrecisionFormat(
    gl.FRAGMENT_SHADER,
    gl.HIGH_FLOAT
  );
  if (!floatTextures || !fragmentPrecision || fragmentPrecision.precision === 0) {
    canvas.style.background = "#050f26";
    return;
  }

  const vertexShaderSource = `
    attribute vec2 a_position;

    void main() {
      gl_Position = vec4(a_position, 0.0, 1.0);
    }
  `;

  const fragmentShaderSource = `
    precision highp float;

    uniform vec2 u_resolution;
    uniform float u_scroll_position;
    uniform vec2 u_center;
    uniform vec2 u_delta_center;
    uniform vec2 u_span;
    uniform highp sampler2D u_reference_orbit;

    const int MAX_ITERATIONS = 512;
    const float ORBIT_TEXTURE_WIDTH = 512.0;

    void main() {
      vec2 viewport = gl_FragCoord.xy / u_resolution;
      float journey = u_scroll_position * u_scroll_position
        * (3.0 - 2.0 * u_scroll_position);
      float iterationLimit = mix(96.0, float(MAX_ITERATIONS), journey);
      float iteration = iterationLimit;
      float escapeMagnitudeSquared = 4.0;
      bool escaped = false;
      vec2 pixelOffset = (viewport - 0.5) * u_span;

      // Z(n + 1) = Z(n)^2 + C
      if (journey < 0.75) {
        vec2 c = u_center + pixelOffset;
        vec2 z = vec2(0.0);

        for (int index = 0; index < MAX_ITERATIONS; index += 1) {
          if (float(index) >= iterationLimit) {
            break;
          }

          float magnitudeSquared = dot(z, z);
          if (magnitudeSquared > 4.0) {
            iteration = float(index);
            escapeMagnitudeSquared = magnitudeSquared;
            escaped = true;
            break;
          }

          z = vec2(
            z.x * z.x - z.y * z.y,
            2.0 * z.x * z.y
          ) + c;
        }
      } else {
        vec2 deltaC = u_delta_center + pixelOffset;
        vec2 deltaZ = vec2(0.0);

        for (int index = 0; index < MAX_ITERATIONS; index += 1) {
          if (float(index) >= iterationLimit) {
            break;
          }

          vec2 referenceZ = texture2D(
            u_reference_orbit,
            vec2((float(index) + 0.5) / ORBIT_TEXTURE_WIDTH, 0.5)
          ).rg;
          vec2 z = referenceZ + deltaZ;
          float magnitudeSquared = dot(z, z);
          if (magnitudeSquared > 4.0) {
            iteration = float(index);
            escapeMagnitudeSquared = magnitudeSquared;
            escaped = true;
            break;
          }

          vec2 referenceTimesDelta = vec2(
            referenceZ.x * deltaZ.x - referenceZ.y * deltaZ.y,
            referenceZ.x * deltaZ.y + referenceZ.y * deltaZ.x
          );
          vec2 deltaSquared = vec2(
            deltaZ.x * deltaZ.x - deltaZ.y * deltaZ.y,
            2.0 * deltaZ.x * deltaZ.y
          );
          deltaZ = 2.0 * referenceTimesDelta + deltaSquared + deltaC;
        }
      }

      vec3 color;
      if (!escaped) {
        color = vec3(5.0, 15.0, 38.0) / 255.0;
      } else {
        float smoothIteration = iteration + 1.0
          - log2(log2(sqrt(max(escapeMagnitudeSquared, 4.000001))));
        float intensity = pow(
          clamp(smoothIteration / iterationLimit, 0.0, 1.0),
          0.46
        ) * 0.5;
        color = vec3(
          2.0 + 18.0 * intensity,
          12.0 + 74.0 * intensity,
          42.0 + 170.0 * intensity
        ) / 255.0;
      }

      gl_FragColor = vec4(color, 1.0);
    }
  `;

  const createShader = (type, source) => {
    const shader = gl.createShader(type);
    gl.shaderSource(shader, source);
    gl.compileShader(shader);

    if (!gl.getShaderParameter(shader, gl.COMPILE_STATUS)) {
      const message = gl.getShaderInfoLog(shader);
      gl.deleteShader(shader);
      throw new Error(message || "Не удалось собрать фрактальный шейдер");
    }

    return shader;
  };

  const vertexShader = createShader(gl.VERTEX_SHADER, vertexShaderSource);
  const fragmentShader = createShader(gl.FRAGMENT_SHADER, fragmentShaderSource);
  const program = gl.createProgram();
  gl.attachShader(program, vertexShader);
  gl.attachShader(program, fragmentShader);
  gl.linkProgram(program);

  if (!gl.getProgramParameter(program, gl.LINK_STATUS)) {
    throw new Error(gl.getProgramInfoLog(program) || "Не удалось собрать фрактальную программу");
  }

  gl.useProgram(program);

  const positionLocation = gl.getAttribLocation(program, "a_position");
  const resolutionLocation = gl.getUniformLocation(program, "u_resolution");
  const scrollPositionLocation = gl.getUniformLocation(program, "u_scroll_position");
  const centerLocation = gl.getUniformLocation(program, "u_center");
  const deltaCenterLocation = gl.getUniformLocation(program, "u_delta_center");
  const spanLocation = gl.getUniformLocation(program, "u_span");
  const referenceOrbitLocation = gl.getUniformLocation(program, "u_reference_orbit");
  const positionBuffer = gl.createBuffer();
  gl.bindBuffer(gl.ARRAY_BUFFER, positionBuffer);
  gl.bufferData(
    gl.ARRAY_BUFFER,
    new Float32Array([-1, -1, 1, -1, -1, 1, -1, 1, 1, -1, 1, 1]),
    gl.STATIC_DRAW
  );
  gl.enableVertexAttribArray(positionLocation);
  gl.vertexAttribPointer(positionLocation, 2, gl.FLOAT, false, 0, 0);

  const referenceOrbit = new Float32Array(REFERENCE_ORBIT_LENGTH * 4);
  let referenceReal = 0;
  let referenceImaginary = 0;
  for (let index = 0; index < REFERENCE_ORBIT_LENGTH; index += 1) {
    const offset = index * 4;
    referenceOrbit[offset] = referenceReal;
    referenceOrbit[offset + 1] = referenceImaginary;
    const nextReal = referenceReal * referenceReal
      - referenceImaginary * referenceImaginary + TARGET_CENTER.real;
    referenceImaginary = 2 * referenceReal * referenceImaginary
      + TARGET_CENTER.imaginary;
    referenceReal = nextReal;
  }

  const referenceOrbitTexture = gl.createTexture();
  gl.activeTexture(gl.TEXTURE0);
  gl.bindTexture(gl.TEXTURE_2D, referenceOrbitTexture);
  gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.NEAREST);
  gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.NEAREST);
  gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE);
  gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);
  gl.texImage2D(
    gl.TEXTURE_2D,
    0,
    gl.RGBA,
    REFERENCE_ORBIT_LENGTH,
    1,
    0,
    gl.RGBA,
    gl.FLOAT,
    referenceOrbit
  );
  gl.uniform1i(referenceOrbitLocation, 0);

  const metricsCanvas = document.createElement("canvas");
  const metricsContext = metricsCanvas.getContext("2d");

  const visibleCharacterCapacity = () => {
    const styles = window.getComputedStyle(document.body);
    const fontSize = Number.parseFloat(styles.fontSize) || 16;
    const lineHeight = Number.parseFloat(styles.lineHeight) || fontSize * 1.42;
    metricsContext.font = `${styles.fontWeight} ${styles.fontSize} ${styles.fontFamily}`;
    const characterWidth = Math.max(1, metricsContext.measureText("М").width);
    const horizontalPadding = window.innerWidth <= 700 ? 12 : 16;
    const textWidth = Math.max(
      characterWidth,
      Math.min(1180, window.innerWidth - horizontalPadding) - characterWidth * 6.5
    );
    const toolbarHeight = document.querySelector(".toolbar-row")
      ?.getBoundingClientRect().height || 0;
    const footerHeight = document.querySelector(".site-footer-bottom")
      ?.getBoundingClientRect().height || 0;
    const textHeight = Math.max(lineHeight, window.innerHeight - toolbarHeight - footerHeight);
    const visibleColumns = Math.max(1, Math.floor(textWidth / characterWidth));
    const visibleRows = Math.max(1, Math.floor(textHeight / lineHeight));
    return visibleColumns * visibleRows;
  };

  const resizeCanvas = () => {
    const cssWidth = Math.max(1, window.innerWidth);
    const cssHeight = Math.max(1, window.innerHeight);
    const visibleCharacters = visibleCharacterCapacity();
    const pixelBudget = Math.max(
      MIN_RENDER_PIXELS,
      Math.min(
        MAX_RENDER_PIXELS,
        visibleCharacters * PIXELS_PER_VISIBLE_CHARACTER
      )
    );
    const pixelScale = Math.min(
      window.devicePixelRatio || 1,
      Math.sqrt(pixelBudget / (cssWidth * cssHeight))
    );
    const width = Math.max(1, Math.round(cssWidth * pixelScale));
    const height = Math.max(1, Math.round(cssHeight * pixelScale));

    if (canvas.width !== width || canvas.height !== height) {
      canvas.width = width;
      canvas.height = height;
      gl.viewport(0, 0, width, height);
    }
  };

  const drawMandelbrot = () => {
    animationFrame = 0;
    resizeCanvas();
    const maximumScroll = Math.max(
      1,
      document.documentElement.scrollHeight - window.innerHeight
    );
    const scrollPosition = Math.min(1, Math.max(0, window.scrollY / maximumScroll));
    const journey = scrollPosition * scrollPosition * (3 - 2 * scrollPosition);
    const zoom = 2 ** (-journey * 16);
    const centerReal = TARGET_CENTER.real
      + (START_CENTER.real - TARGET_CENTER.real) * zoom;
    const centerImaginary = TARGET_CENTER.imaginary
      + (START_CENTER.imaginary - TARGET_CENTER.imaginary) * zoom;
    const spanX = 3.15 * zoom;
    const spanY = spanX * canvas.height / canvas.width;

    gl.uniform2f(resolutionLocation, canvas.width, canvas.height);
    gl.uniform1f(scrollPositionLocation, scrollPosition);
    gl.uniform2f(
      centerLocation,
      centerReal,
      centerImaginary
    );
    gl.uniform2f(
      deltaCenterLocation,
      centerReal - TARGET_CENTER.real,
      centerImaginary - TARGET_CENTER.imaginary
    );
    gl.uniform2f(spanLocation, spanX, spanY);
    gl.drawArrays(gl.TRIANGLES, 0, 6);
  };

  const scheduleDraw = () => {
    if (!animationFrame) {
      animationFrame = window.requestAnimationFrame(drawMandelbrot);
    }
  };

  scheduleDraw();
  window.addEventListener("scroll", () => {
    window.clearTimeout(scrollIdleTimer);
    scrollIdleTimer = window.setTimeout(() => {
      scheduleDraw();
    }, SCROLL_IDLE_DELAY);
  }, { passive: true });
  window.addEventListener("resize", scheduleDraw);
})();
