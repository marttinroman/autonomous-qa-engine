import { validateOpenApiContent } from '@utils/schemaValidator';
import { resolveEnvironmentConfig } from '@variables';
import { describe, expect, it } from 'bun:test';

describe('resolveEnvironmentConfig (FR-023)', () => {
  it('defaults cleanly to local environment when TEST_ENV is unset (ATP-29-01)', () => {
    const cfg = resolveEnvironmentConfig({});
    expect(cfg.envName).toBe('local');
    expect(cfg.webUrl).toBe('http://localhost:3000');
    expect(cfg.apiUrl).toBe('http://localhost:3000/api/v1');
    expect(cfg.slaP95Ms).toBe(500);
    expect(cfg.slaP99Ms).toBe(1000);
    expect(cfg.aiSimilarityThreshold).toBe(0.8);
    expect(cfg.aiFaithfulnessThreshold).toBe(0.85);
    expect(cfg.isCi).toBe(false);
  });

  it('switches to staging and production when explicit URLs are provided (ATP-29-02)', () => {
    const staging = resolveEnvironmentConfig({
      TEST_ENV: 'staging',
      STAGING_WEB_URL: 'https://staging.example.com',
      STAGING_API_URL: 'https://staging.example.com/api/v1',
      API_SLA_P95_MS: '350',
      AI_SIMILARITY_THRESHOLD: '0.88',
      CI: 'true',
    });
    expect(staging.envName).toBe('staging');
    expect(staging.webUrl).toBe('https://staging.example.com');
    expect(staging.apiUrl).toBe('https://staging.example.com/api/v1');
    expect(staging.slaP95Ms).toBe(350);
    expect(staging.aiSimilarityThreshold).toBe(0.88);
    expect(staging.isCi).toBe(true);

    const prod = resolveEnvironmentConfig({
      TEST_ENV: 'production',
      PROD_WEB_URL: 'https://app.example.com',
      PROD_API_URL: 'https://api.example.com/v1',
    });
    expect(prod.envName).toBe('production');
    expect(prod.webUrl).toBe('https://app.example.com');
    expect(prod.apiUrl).toBe('https://api.example.com/v1');
  });

  it('fails fast on unsupported TEST_ENV or missing remote URLs (ATP-29-03)', () => {
    expect(() => resolveEnvironmentConfig({ TEST_ENV: 'stagin' })).toThrow(
      'Invalid TEST_ENV="stagin"',
    );
    expect(() => resolveEnvironmentConfig({ TEST_ENV: 'staging' })).toThrow(
      'Missing required STAGING_WEB_URL or STAGING_API_URL',
    );
    expect(() =>
      resolveEnvironmentConfig({ TEST_ENV: 'production', PROD_WEB_URL: 'https://app.example.com' }),
    ).toThrow('Missing required PROD_WEB_URL or PROD_API_URL');
  });

  it('fails fast on invalid numeric SLA or AI thresholds', () => {
    expect(() => resolveEnvironmentConfig({ API_SLA_P95_MS: '-10' })).toThrow(
      'Invalid API_SLA_P95_MS',
    );
    expect(() => resolveEnvironmentConfig({ AI_SIMILARITY_THRESHOLD: '0' })).toThrow(
      'Invalid AI_SIMILARITY_THRESHOLD',
    );
    expect(() => resolveEnvironmentConfig({ AI_FAITHFULNESS_THRESHOLD: '85' })).toThrow(
      'Invalid AI_FAITHFULNESS_THRESHOLD',
    );
  });
});

describe('validateOpenApiContent (FR-007 / ATP-13-02)', () => {
  it('accepts valid OpenAPI YAML and counts endpoints', () => {
    const validYaml = [
      'openapi: 3.0.3',
      'info:',
      '  title: Sample API',
      '  version: 1.0.0',
      'paths:',
      '  /health:',
      '    get:',
      '      responses:',
      '        "200":',
      '          description: OK',
      '  /auth/login:',
      '    post:',
      '      responses:',
      '        "200":',
      '          description: OK',
    ].join('\n');

    const res = validateOpenApiContent(validYaml);
    expect(res.valid).toBe(true);
    expect(res.endpointCount).toBe(2);
  });

  it('rejects empty, malformed YAML, or non-OpenAPI documents cleanly', () => {
    expect(validateOpenApiContent('').valid).toBe(false);
    expect(validateOpenApiContent('openapi: [unclosed').valid).toBe(false);
    expect(validateOpenApiContent('name: not-an-openapi-doc\nversion: 1.0.0').valid).toBe(false);
  });
});
