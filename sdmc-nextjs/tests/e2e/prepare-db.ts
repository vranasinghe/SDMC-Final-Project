// node tests/e2e/prepare-db.ts — migrates, empties and seeds the TEST database (TEST_DATABASE_URL)
// with today's website content, for the e2e suite (tests/e2e/global-setup.ts) and the visual
// tools (scripts/regression.ts). Never touches DATABASE_URL.
import { loadConfig } from '../../src/config/load.ts';
import { createDb } from '../../src/server/db/client.ts';
import { importConfig } from '../../src/server/seed/import-config.ts';
import { migrateTestDatabase, resetDatabase, testDatabaseUrl } from '../helpers/test-database.ts';

const url = testDatabaseUrl();
migrateTestDatabase(url);
const database = createDb(url);
try {
  await resetDatabase(database);
  const report = await importConfig(database, loadConfig().config);
  if (report.publishFailures.length) throw new Error(`seed publication failures:\n${report.publishFailures.join('\n')}`);
} finally {
  await database.$disconnect();
}
