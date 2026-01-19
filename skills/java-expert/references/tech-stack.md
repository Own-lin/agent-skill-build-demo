# Tech Stack & Best Practices

Use this guide for technology selection and configuration.

## 1. Spring Boot
- **Version**: Prefer LTS versions (currently 3.x).
- **Configuration**:
  - Use `application.yml` over properties.
  - Externalize secrets (Env Vars / Vault), NEVER commit to git.
- **Monitoring**: Always enable `actuator` (health, metrics, prometheus).
- **Testing**: Use `@DataJpaTest` for DB, `@WebMvcTest` for Controllers, not just `@SpringBootTest` (too slow).

## 2. Library Recommendations (The "Standard" Stack)
- **JSON**: `Jackson` (Standard). Avoid Fastjson (Security vulnerabilities).
- **Utils**: `Apache Commons Lang3` or `Guava`.
- **Bean Mapping**: `MapStruct` (Compile-time, fast) > `BeanUtils` (Reflection, slow).
- **Validation**: `Hibernate Validator` (Bean Validation API).
- **Logging**: `SLF4J` + `Logback` (Default).
  - *Rule*: Never use `System.out.println`.
- **Date/Time**: `java.time.*` (Instant, LocalDateTime) > `java.util.Date`.

## 3. Middleware Configuration

### Redis
- **Client**: `Lettuce` (Default, Netty-based) or `Jedis`.
- **Serialization**: Use `GenericJackson2JsonRedisSerializer` for value readability, but `StringRedisSerializer` for keys.

### Kafka / RabbitMQ
- **Reliability**:
  - *Producer*: `acks=all` (Kafka), Confirm Callback.
  - *Consumer*: Manual Ack (don't auto-ack until logic completes).
- **Idempotency Key**: Message ID or Business Key.

### Database (MySQL/PostgreSQL)
- **Driver**: Use Type-4 drivers.
- **Timezone**: Set server & session timezone to UTC to avoid drift.
- **Charset**: `utf8mb4` (Support Emoji).

## 4. Cloud Native
- **Docker**:
  - Use `Eclipse Temurin` JRE (Alpine or Slim) for small images.
  - Layering: Separate dependencies from application code for caching.
- **K8s**:
  - Define `requests` (guaranteed) and `limits` (burst).
  - Liveness Probe: `/actuator/health/liveness`.
  - Readiness Probe: `/actuator/health/readiness`.
