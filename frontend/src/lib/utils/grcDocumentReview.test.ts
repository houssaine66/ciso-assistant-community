import { describe, expect, it } from "vitest";
import { DocumentContainerSchema } from "./schemas";
const base = { folder: "00000000-0000-4000-8000-000000000001" };
describe("GRC document review", () => {
 it("accepts valid values", () => { expect(DocumentContainerSchema.safeParse({ ...base, review_frequency_months: 12, last_review_date: "2026-01-15", next_review_date: "2027-01-15" }).success).toBe(true); });
 it("accepts empty fields", () => { expect(DocumentContainerSchema.safeParse({ ...base, review_frequency_months: "", last_review_date: "", next_review_date: "" }).success).toBe(true); });
 it.each([0, -1, 121, 1.5])("rejects invalid frequency %s", (value) => { expect(DocumentContainerSchema.safeParse({ ...base, review_frequency_months: value }).success).toBe(false); });
 it("rejects invalid dates", () => { expect(DocumentContainerSchema.safeParse({ ...base, next_review_date: "2026-13-40" }).success).toBe(false); });
});
