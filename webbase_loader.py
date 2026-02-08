from langchain_community.document_loaders import WebBaseLoader

loader = WebBaseLoader(
    web_paths=["https://www.flipkart.com/google-pixel-10-indigo-256-gb/p/itmb05d65622b9dd?pid=MOBHEXHRFEFHHU7Z&lid=LSTMOBHEXHRFEFHHU7ZZDUWDK&marketplace=FLIPKART&store=tyy%2F4io&srno=b_1_1&otracker=CLP_Filters&fm=organic&iid=en_LACX8F5KSIROuHYgOgjNeV0yIxHn5TQwCbnQaLVefBNdo-74lg5ZC40rb4Wd5ay-2BDxoKoYfUsJr1e1X6_NoA%3D%3D&ppt=clp&ppn=mobile-phones-store&ssid=03os989sr40000001766679902647"]
)


docs = loader.load()

print(len(docs))

print(docs[0].page_content)

