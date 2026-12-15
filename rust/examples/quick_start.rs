use crawlora_goldin::{Client, GoldinSearchParams, ModelGoldinSearchResponseDoc};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .goldin
        .search(GoldinSearchParams {
            keyword: Some("Jordan".to_owned()),
            ..Default::default()
        })
        .await?;
    let data: ModelGoldinSearchResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
