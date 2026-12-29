import 'dotenv/config';

export type Environment = 'local' | 'staging' | 'production';

export interface EnvironmentConfig {
  envName: Environment
  webUrl: string
  apiUrl: string
  userEmail: string
  userPassword?: string
  authToken?: string
  slaP95Ms: number
  slaP99Ms: number
  aiSimilarityThreshold: number
  aiFaithfulnessThreshold: number
  isCi: boolean
}

const VALID_ENVIRONMENTS: ReadonlySet<string> = new Set(['local', 'staging', 'production']);

function parsePositiveNumber(raw: string | undefined, fallback: number, name: string): number {
  const value = raw !== undefined && raw !== '' ? Number(raw) : fallback;
  if (!Number.isFinite(value) || value <= 0) {
    throw new Error(`[Config] Invalid ${name}="${raw}". Expected a positive number.`);
  }
  return value;
}

function parseUnitInterval(raw: string | undefined, fallback: number, name: string): number {
  const value = raw !== undefined && raw !== '' ? Number(raw) : fallback;
  if (!Number.isFinite(value) || value <= 0 || value > 1) {
    throw new Error(`[Config] Invalid ${name}="${raw}". Expected a number in range (0.0, 1.0].`);
  }
  return value;
}

/**
 * Resolves and validates environment configuration with fail-fast checks (FR-023).
 */
export function resolveEnvironmentConfig(
  env: Record<string, string | undefined> = process.env,
): EnvironmentConfig {
  const rawEnv = (env.TEST_ENV || 'local').trim().toLowerCase();
  if (!VALID_ENVIRONMENTS.has(rawEnv)) {
    throw new Error(
      `[Config] Invalid TEST_ENV="${env.TEST_ENV}". Expected one of: local, staging, production.`,
    );
  }

  const activeEnv = rawEnv as Environment;
  let webUrl: string;
  let apiUrl: string;

  if (activeEnv === 'local') {
    webUrl = env.LOCAL_WEB_URL?.trim() || 'http://localhost:3000';
    apiUrl = env.LOCAL_API_URL?.trim() || 'http://localhost:3000/api/v1';
  }
  else if (activeEnv === 'staging') {
    const stagingWeb = env.STAGING_WEB_URL?.trim();
    const stagingApi = env.STAGING_API_URL?.trim();
    if (!stagingWeb || !stagingApi) {
      throw new Error(
        '[Config] Missing required STAGING_WEB_URL or STAGING_API_URL when TEST_ENV="staging".',
      );
    }
    webUrl = stagingWeb;
    apiUrl = stagingApi;
  }
  else {
    const prodWeb = env.PROD_WEB_URL?.trim();
    const prodApi = env.PROD_API_URL?.trim();
    if (!prodWeb || !prodApi) {
      throw new Error(
        '[Config] Missing required PROD_WEB_URL or PROD_API_URL when TEST_ENV="production".',
      );
    }
    webUrl = prodWeb;
    apiUrl = prodApi;
  }

  return {
    envName: activeEnv,
    webUrl,
    apiUrl,
    userEmail: env.TEST_USER_EMAIL || 'alex.sdet@example.com',
    userPassword: env.TEST_USER_PASSWORD || 'SecurePassword123!',
    authToken: env.TEST_AUTH_TOKEN || '',
    slaP95Ms: parsePositiveNumber(env.API_SLA_P95_MS, 500, 'API_SLA_P95_MS'),
    slaP99Ms: parsePositiveNumber(env.API_SLA_P99_MS, 1000, 'API_SLA_P99_MS'),
    aiSimilarityThreshold: parseUnitInterval(
      env.AI_SIMILARITY_THRESHOLD,
      0.8,
      'AI_SIMILARITY_THRESHOLD',
    ),
    aiFaithfulnessThreshold: parseUnitInterval(
      env.AI_FAITHFULNESS_THRESHOLD,
      0.85,
      'AI_FAITHFULNESS_THRESHOLD',
    ),
    isCi: env.CI === 'true',
  };
}

export const config: EnvironmentConfig = resolveEnvironmentConfig(process.env);

export default config;
