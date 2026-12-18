normals = Join[{{1, 0, 0}, {-1, 0, 0}},
   Flatten[Table[Prepend[z, sign], {sign, {1, -1}},
     {z, {{1, 0}, {0, 1}, {-1, 1}, {-1, 0}, {0, -1}, {1, -1}}}], 1]];
bounds = Join[{1, 1}, ConstantArray[2, 12]];
facetIds = Range[Length[normals]];
triples = Select[Subsets[facetIds, {3}], Det[normals[[#]]] != 0 &];
vertices = Union@Select[
    (LinearSolve[normals[[#]], bounds[[#]]] &) /@ triples,
    And @@ MapThread[LessEqual, {normals.#, bounds}] &];
incidence[point_] := Select[facetIds, normals[[#]].point == bounds[[#]] &];
incidenceLists = incidence /@ vertices;
vertexIds = Range[Length[vertices]];
facetVertices = Table[Select[vertexIds, MemberQ[incidenceLists[[#]], face] &], {face, facetIds}];
edgeFacets = Select[Subsets[facetIds, {2}], Length[Intersection @@ facetVertices[[#]]] == 2 &];
edges = Union[(Intersection @@ facetVertices[[#]] &) /@ edgeFacets];
edgeIncidence = (Intersection @@ incidenceLists[[#]] &) /@ edges;
edgeRanks = Union[MatrixRank[normals[[#]]] & /@ edgeIncidence];
vertexRanks = Union[MatrixRank[normals[[#]]] & /@ incidenceLists];
Print["(vertices, edges, facets) = ", {Length[vertices], Length[edges], Length[facetIds]}];
Print["vertex (t coordinate, incident facets) = ", Tally[Transpose[{vertices[[All, 1]], Length /@ incidenceLists}]]];
Print["Number of incident facets per edge = ", Union[Length /@ edgeIncidence]];
Print["Ranks of normals at edges = ", edgeRanks];
Print["Ranks of normals at vertices = ", vertexRanks];
Print["Facet, edge, vertex affine hulls suffice: ",
  {Length[vertices], Length[edges], Length[facetIds]} == {18, 30, 14} &&
  edgeRanks == {2} && vertexRanks == {3}];
If[{Length[vertices], Length[edges], Length[facetIds]} != {18, 30, 14} ||
   edgeRanks != {2} || vertexRanks != {3}, Exit[1]];
