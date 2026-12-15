require "json"
require "net/http"
require "uri"

module Crawlora
  module Goldin
    module Errors
      class Error < StandardError
        attr_reader :status, :operation_id, :body

        def initialize(message, status: nil, operation_id: nil, body: nil)
          super(message)
          @status, @operation_id, @body = status, operation_id, body
        end
      end
      class ClientError < Error; end
      class ServerError < Error; end
      class NetworkError < Error; end
    end

    OPERATIONS = JSON.parse(<<~'JSON').freeze
      {"goldin-auctions": {"bodyParam": null, "bodyRequired": false, "id": "goldin-auctions", "method": "GET", "params": [{"description": "asc (oldest first) or desc (newest first, default)", "enum": ["asc", "desc"], "in": "query", "name": "order", "type": "string"}], "path": "/goldin/auctions", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["asc", "desc"], "in": "query", "name": "order", "type": "string"}], "security": ["ApiKeyAuth"]}, "goldin-categories": {"bodyParam": null, "bodyRequired": false, "id": "goldin-categories", "method": "GET", "params": [{"description": "Auction (default) or Fixed_Price -- selects which lot pool to discover enums for", "enum": ["Auction", "Fixed_Price"], "in": "query", "name": "auction_type", "type": "string"}], "path": "/goldin/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["Auction", "Fixed_Price"], "in": "query", "name": "auction_type", "type": "string"}], "security": ["ApiKeyAuth"]}, "goldin-listing": {"bodyParam": null, "bodyRequired": false, "id": "goldin-listing", "method": "GET", "params": [{"description": "The lot's meta_slug, from a goldin-search result", "in": "query", "name": "slug", "required": true, "type": "string", "x-example": "2002-03-upper-deck-mj-tribute-michael-jordan-milestones-m2-michael-jor1lwys"}], "path": "/goldin/listing", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "slug", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "goldin-search": {"bodyParam": null, "bodyRequired": false, "id": "goldin-search", "method": "GET", "params": [{"description": "Auction (default) or Fixed_Price -- selects which lot pool to search", "enum": ["Auction", "Fixed_Price"], "in": "query", "name": "auction_type", "type": "string"}, {"description": "Free-text search across lot titles/descriptions", "in": "query", "name": "keyword", "type": "string"}, {"description": "One value from goldin-categories' category field", "in": "query", "name": "category", "type": "string", "x-example": "Sport"}, {"description": "One value from goldin-categories' sub_category field", "in": "query", "name": "sub_category", "type": "string", "x-example": "Baseball"}, {"description": "One value from goldin-categories' certification field", "in": "query", "name": "certification", "type": "string", "x-example": "PSA"}, {"description": "One value from goldin-categories' item_type field", "in": "query", "name": "item_type", "type": "string", "x-example": "Single Cards"}, {"description": "One auction id from goldin-categories' auctions field -- only meaningful for auction_type Auction", "in": "query", "name": "auction_id", "type": "string"}, {"description": "One value from goldin-categories' own sort field for the same auction_type. Auction pool: Featured (default), Ending_Soonest, Highest_Bids, Lowest_Bids, Most_Bids, Least_Bids, Most_Recent_Bids, Highest_Lot_Number, Recently_Started. Fixed Price pool: Recently_Created (default), Highest_Bids, Lowest_Bids", "enum": ["Featured", "Ending_Soonest", "Highest_Bids", "Lowest_Bids", "Most_Bids", "Least_Bids", "Most_Recent_Bids", "Highest_Lot_Number", "Recently_Started", "Recently_Created"], "in": "query", "name": "sort", "type": "string"}, {"description": "1-based page number, defaults to 1", "in": "query", "name": "page", "type": "integer"}, {"description": "Page size, defaults to 24, capped at 96", "in": "query", "name": "page_size", "type": "integer"}], "path": "/goldin/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["Auction", "Fixed_Price"], "in": "query", "name": "auction_type", "type": "string"}, {"in": "query", "name": "keyword", "type": "string"}, {"in": "query", "name": "category", "type": "string"}, {"in": "query", "name": "sub_category", "type": "string"}, {"in": "query", "name": "certification", "type": "string"}, {"in": "query", "name": "item_type", "type": "string"}, {"in": "query", "name": "auction_id", "type": "string"}, {"enum": ["Featured", "Ending_Soonest", "Highest_Bids", "Lowest_Bids", "Most_Bids", "Least_Bids", "Most_Recent_Bids", "Highest_Lot_Number", "Recently_Started", "Recently_Created"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "page_size", "type": "integer"}], "security": ["ApiKeyAuth"]}, "goldin-suggest": {"bodyParam": null, "bodyRequired": false, "id": "goldin-suggest", "method": "GET", "params": [{"description": "Partial search query, e.g. \\", "in": "query", "name": "keyword", "type": "string"}, {"description": "Max suggestions to return, defaults to 8, capped at 20", "in": "query", "name": "limit", "type": "integer"}], "path": "/goldin/suggest", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "keyword", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["goldin-auctions", "goldin-categories", "goldin-listing", "goldin-search", "goldin-suggest"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-goldin-ruby/0.1.0", transport: nil)
        @api_key = api_key
        @base_url = base_url.to_s.sub(%r{/+$}, "")
        @timeout = Float(timeout)
        @user_agent = user_agent
        @transport = transport
        @closed = false
      end

      def request(operation_id, params = {}, response_type: :auto)
        raise Errors::ClientError, "client is closed" if @closed
        operation_id = operation_id.to_s
        operation = OPERATIONS[operation_id]
        raise Errors::ClientError.new("unknown operation: #{operation_id}", operation_id: operation_id) unless operation
        raise Errors::ClientError.new("Crawlora API key is required", operation_id: operation_id) if @api_key.nil? || @api_key.to_s.empty?
        normalized = params.each_with_object({}) { |(key, value), out| out[key.to_s] = value }
        payload = request_body(operation, normalized)
        url = build_url(operation, normalized)
        uri = URI.parse(url)
        request = operation["method"] == "POST" ? Net::HTTP::Post.new(uri) : Net::HTTP::Get.new(uri)
        unless payload.nil?
          request.body = payload
          request["Content-Type"] = "application/json"
        end
        request["x-api-key"] = @api_key
        request["User-Agent"] = @user_agent
        request["Accept"] = operation["produces"].include?("text/plain") ? "application/json, text/plain" : "application/json"
        begin
          if @transport
            response = if operation["method"] == "POST"
              @transport.call(url, request.to_hash, @timeout, "POST", payload)
            else
              @transport.call(url, request.to_hash, @timeout)
            end
            status = Integer(response.fetch(:status) { response.fetch("status") })
            body = response.fetch(:body) { response.fetch("body", "") }
            headers = response.fetch(:headers) { response.fetch("headers", {}) }
            content_type = headers["content-type"] || headers["Content-Type"]
          else
            http = Net::HTTP.new(uri.host, uri.port)
            http.use_ssl = uri.scheme == "https"
            http.open_timeout = @timeout
            http.read_timeout = @timeout
            response = http.start { |connection| connection.request(request) }
            status = response.code.to_i
            body = response.body
            content_type = response["content-type"]
          end
        rescue Timeout::Error, SocketError, SystemCallError, IOError, EOFError, Net::HTTPBadResponse, Net::ProtocolError, OpenSSL::SSL::SSLError => error
          raise Errors::NetworkError.new("Crawlora request failed: #{error.message}", operation_id: operation_id)
        end
        unless status >= 200 && status < 300
          klass = status >= 500 ? Errors::ServerError : Errors::ClientError
          raise klass.new("Crawlora returned HTTP #{status}", status: status, operation_id: operation_id, body: body)
        end
        parse_response(body, content_type, operation, normalized, response_type)
      end

      def close
        @closed = true
      end

      def closed?
        @closed
      end

      def with
        return self unless block_given?
        yield self
      ensure
        close if block_given?
      end

      def self.operation_count
        OPERATION_COUNT
      end

      def self.operation_ids
        OPERATION_IDS
      end

      def self.operations
        OPERATIONS
      end

            define_method('auctions') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('goldin-auctions', params, response_type: response_type)
      end
      define_method('categories') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('goldin-categories', params, response_type: response_type)
      end
      define_method('listing') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('goldin-listing', params, response_type: response_type)
      end
      define_method('search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('goldin-search', params, response_type: response_type)
      end
      define_method('suggest') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('goldin-suggest', params, response_type: response_type)
      end

      private

      # POST operations take their JSON body under the body parameter name or "body".
      def request_body(operation, params)
        name = operation["bodyParam"]
        return nil if name.nil?
        value = params.key?(name) ? params[name] : params["body"]
        if value.nil?
          raise Errors::ClientError.new("missing request body: #{name}", operation_id: operation["id"]) if operation["bodyRequired"]
          return nil
        end
        value.is_a?(String) ? value : JSON.generate(value)
      end

      def build_url(operation, params)
        known = operation["params"].map { |param| param["name"] }
        known << "body" if operation["bodyParam"]
        unknown = params.keys - known
        raise Errors::ClientError.new("unknown parameters: #{unknown.join(', ')}", operation_id: operation["id"]) unless unknown.empty?
        path = operation["path"].dup
        operation["params"].select { |param| param["in"] == "path" }.each do |param|
          value = params[param["name"]]
          raise Errors::ClientError.new("missing path parameter: #{param['name']}", operation_id: operation["id"]) if value.nil?
          path.sub!("{" + param["name"] + "}", percent_encode(value.to_s))
        end
        pairs = []
        operation["queryParams"].each do |param|
          name = param["name"]
          value = params.key?(name) ? params[name] : param["default"]
          if value.nil?
            raise Errors::ClientError.new("missing query parameter: #{name}", operation_id: operation["id"]) if param["required"]
            next
          end
          enum_values = param["enum"] || (param["items"] && param["items"]["enum"])
          if enum_values && !(value.is_a?(Array) ? value : [value]).all? { |item| enum_values.map(&:to_s).include?(item.to_s) }
            raise Errors::ClientError.new("invalid value for #{name}", operation_id: operation["id"])
          end
          if value.is_a?(Array)
            format = param["collectionFormat"] || "csv"
            if format == "multi"
              value.each { |item| pairs << [name, scalar(item)] }
            else
              separator = {"csv" => ",", "ssv" => " ", "tsv" => "\t", "pipes" => "|"}[format] || ","
              pairs << [name, value.map { |item| scalar(item) }.join(separator)]
            end
          else
            pairs << [name, scalar(value)]
          end
        end
        query = pairs.map { |name, value| "#{percent_encode(name)}=#{percent_encode(value)}" }.join("&")
        @base_url + path + (query.empty? ? "" : "?" + query)
      end

      def scalar(value)
        value == true ? "true" : (value == false ? "false" : value.to_s)
      end

      def percent_encode(value)
        URI::DEFAULT_PARSER.escape(value.to_s, /[^A-Za-z0-9\-._~]/)
      end

      def parse_response(body, content_type, operation, params, response_type)
        type = response_type.to_s
        raise Errors::ClientError.new("response_type must be auto, json, or text", operation_id: operation["id"]) unless %w[auto json text].include?(type)
        format = operation["params"].find { |param| param["name"] == "format" }
        text_formats = format && format["enum"] ? format["enum"].reject { |value| %w[json application/json].include?(value.to_s.downcase) } : []
        raw_format = params["format"] && text_formats.include?(params["format"].to_s)
        json_format = format && format["enum"] && format["enum"].any? { |value| %w[json application/json].include?(value.to_s.downcase) } && %w[json application/json].include?(params["format"].to_s.downcase)
        is_json = json_format || content_type.to_s.downcase.include?("json") || operation["produces"] == ["application/json"]
        return body if type == "text" || raw_format || (type == "auto" && !is_json)
        JSON.parse(body)
      rescue JSON::ParserError => error
        raise Errors::Error.new("invalid JSON response from Crawlora: #{error.message}", operation_id: operation["id"], body: body)
      end

      public
    end
  end
end
