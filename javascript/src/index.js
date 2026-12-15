import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class GoldinClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-goldin-js/0.1.0" });
    this["auctions"] = (...args) => this.request("goldin-auctions", ...args);
    this["categories"] = (...args) => this.request("goldin-categories", ...args);
    this["listing"] = (...args) => this.request("goldin-listing", ...args);
    this["search"] = (...args) => this.request("goldin-search", ...args);
    this["suggest"] = (...args) => this.request("goldin-suggest", ...args);
  }
}

export { GoldinClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default GoldinClient;
