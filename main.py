import news_requests.data_gathering as nr

def main():
    # print(get_api_info("carros"))

    result = nr.article_response()
    print(result)

if __name__ == "__main__":
    main()
