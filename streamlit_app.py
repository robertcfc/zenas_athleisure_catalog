# Import python packages
import streamlit as st
from snowflake.snowpark.functions import col 
from snowflake.snowpark.context import get_active_session

# Write directly to the app
st.title(f"Zena's Amazing Athleisure Catalog")

# Need this code for this to work in Streamlit
cnx = st.connection("snowflake", type="snowflake")
session=cnx.session()

my_dataframe = session.table("zenas_athleisure_db.products.catalog_for_website").select(col('COLOR_OR_STYLE'))
sweatsuit_list = [row.COLOR_OR_STYLE for row in my_dataframe.collect()]


select_sweatsuit = st.selectbox("Pick a sweatsuit color or style:", sweatsuit_list)

if select_sweatsuit:
    my_show_color_or_style = f"""
        SELECT
            color_or_style,
            size_list,
            upsell_product_desc
        FROM zenas_athleisure_db.products.catalog_for_website
        WHERE color_or_style = '{select_sweatsuit}';
    """
result_df = session.sql(my_show_color_or_style).collect()
st.write(result_df[0]['COLOR_OR_STYLE'])

image_url_df = session.sql(f"""
        SELECT file_url 
        FROM zenas_athleisure_db.products.catalog_for_website
        WHERE color_or_style = '{select_sweatsuit}';
    """).collect()

if image_url_df:
    # Get the image URL for the selected sweatsuit
    
    image_url = image_url_df[0]['FILE_URL']
    caption_df = session.sql(f"""
        SELECT CONCAT('Our warm, comfortable ', color_or_style, ' sweatsuit!') AS description
        FROM zenas_athleisure_db.products.catalog_for_website
        WHERE color_or_style = '{select_sweatsuit}';
    """).collect()
    caption_text = caption_df[0]['DESCRIPTION']
    st.image(image_url, caption=caption_text)
else:
    st.warning("No image found for this sweatsuit.")

result_df = session.sql(my_show_color_or_style).collect()
st.write(result_df[0]['SIZE_LIST'])
result_df = session.sql(my_show_color_or_style).collect()
st.write(result_df[0]['UPSELL_PRODUCT_DESC'])


