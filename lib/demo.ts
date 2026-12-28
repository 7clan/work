import { packages, providers, outcomes } from "./catalog.ts";
export type Query = Record<string, string | string[] | undefined>;
export function parseDemo(query: Query) {
  const selectedPackage = packages.find(p => p.id === query.package);
  const selectedProvider = providers.find(p => p.id === query.provider);
  const selectedOutcome = outcomes.find(o => o.id === query.result);
  const invalid = (query.package !== undefined && !selectedPackage)
    || (query.provider !== undefined && !selectedProvider)
    || (query.result !== undefined && (!selectedOutcome || !selectedPackage || !selectedProvider));
  return { selectedPackage, selectedProvider, selectedOutcome: invalid ? undefined : selectedOutcome, invalid };
}
