require_relative "lib/crawlora/goldin/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-goldin"
  spec.version = Crawlora::Goldin::VERSION
  spec.summary = "Goldin API client for Crawlora (5 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted Goldin API. Access collectible auctions, listing details, categories, search, and suggestions. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=goldin-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-goldin", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-goldin/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
