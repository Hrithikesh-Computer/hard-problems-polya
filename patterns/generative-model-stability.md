# Generative Model Stability

- **Recognise it when:** a model generates samples and the objective alternates between a generator and critic or reverses a noise process.
- **Core idea:** evaluate distributional behavior, diversity, and held-out likelihood rather than only optimizing the critic or denoiser loss.
- **Template code:** fixed seed -> toy target -> forward noising/adversarial objective -> reverse/generator samples -> histogram or moment comparison.
- **Problems that used it:** tiny GAN, diffusion toy.
- **Common pitfalls:** mode collapse, discriminator dominance, unstable learning rates, misleading visual samples, and no held-out distribution metric.
