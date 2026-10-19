 -- Convert a question to an embedding and find the closest matching reviews
 DECLARE @userQuestion NVARCHAR(1000) = 'What mountain bike can handle really technical rocky trails?';
 DECLARE @questionVector VECTOR(1536);

 -- Generate embedding for the question
 SELECT @questionVector = AI_GENERATE_EMBEDDINGS(@userQuestion USE MODEL my_embedding_model);

 -- Find the top 5 most relevant reviews using ANN vector search
 SELECT
     p.Name AS ProductName,
     p.ListPrice,
     pc.Name AS Category,
     r.Rating,
     r.ReviewTitle,
     r.ReviewText,
     vs.distance AS Distance
 FROM VECTOR_SEARCH(
     TABLE = dbo.ProductReview AS r,
     COLUMN = ReviewVector,
     SIMILAR_TO = @questionVector,
     METRIC = 'cosine'
 ) AS vs
 INNER JOIN SalesLT.Product p 
     ON r.ProductID = p.ProductID
 INNER JOIN SalesLT.ProductCategory pc 
     ON p.ProductCategoryID = pc.ProductCategoryID
 FOR JSON PATH;
 GO